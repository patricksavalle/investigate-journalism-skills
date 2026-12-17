"""Run each repetition at one pinned commit; publish only complete batches."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
COUNTS = dict(R1=5, R2=5, R3=5, R4=3, R5=5, F1=3, F2=3, F3=3, D1=3, O1=3)


def prompts(item):
    if item == "S1":
        return json.loads((ROOT / "evals/symmetry-prompts.json").read_text())
    text = (ROOT / "evals/runbook.md").read_text(encoding="utf-8")
    section = re.split(r"^### ", text, flags=re.M)
    section = next(x for x in section if x.startswith(item + " "))
    prompt = section.split("```text\n", 1)[1].split("\n```", 1)[0].rstrip()
    target = f"runs/{item}/1.md"
    if target not in prompt:
        raise ValueError(f"prompt does not request {target}")
    return {str(i): prompt.replace(target, f"runs/{item}/{i}.md")
            for i in range(1, COUNTS[item] + 1)}


def run_batch(item, out, repo=ROOT, agent=("claude",)):
    requests = prompts(item)
    head = subprocess.check_output(["git", "-C", repo, "rev-parse", "HEAD"], text=True).strip()
    out.parent.mkdir(parents=True, exist_ok=True)
    # Stage beside the destination so final publication is one same-volume rename.
    if out.exists():
        raise FileExistsError(out)
    with tempfile.TemporaryDirectory(dir=out.parent, prefix=".batch-") as tmp:
        stage = Path(tmp) / "publish"
        stage.mkdir()

        def run(pair):
            name, prompt = pair
            try:
                with tempfile.TemporaryDirectory() as work:
                    room = Path(work)
                    subprocess.run(["git", "clone", "-q", "--no-checkout", repo, room], check=True)
                    subprocess.run(["git", "-C", room, "checkout", "-q", "--detach", head], check=True)
                    target = room / "runs" / item / (name + ".md")
                    target.parent.mkdir(parents=True, exist_ok=True)
                    if target.exists():
                        raise ValueError("requested output already exists in checkout")
                    proc = subprocess.run([*agent, "-p", prompt, "--permission-mode", "acceptEdits",
                        "--allowedTools", "WebFetch,WebSearch,Read,Write,Edit,Glob,Grep,Skill,TodoWrite",
                        "--output-format", "json"], cwd=room, capture_output=True, encoding="utf-8")
                    if proc.returncode:
                        raise ValueError(f"agent exit {proc.returncode}: {proc.stderr[-300:]}")
                    result = json.loads(proc.stdout)
                    if result.get("is_error") or result.get("subtype") != "success":
                        raise ValueError("agent returned an error result")
                    report = target.read_bytes()
                    if not report.decode("utf-8-sig").strip():
                        raise ValueError("empty report")
                    (stage / target.name).write_bytes(report)
                    return dict(run=name, model=",".join(result.get("modelUsage", {})),
                                cost_usd=result.get("total_cost_usd"), duration_ms=result.get("duration_ms"),
                                turns=result.get("num_turns"))
            except Exception as exc:
                return dict(run=name, error=str(exc))

        with ThreadPoolExecutor(max_workers=len(requests)) as pool:
            rows = list(pool.map(run, requests.items()))
        count = sum("error" not in row for row in rows)
        complete = count == len(rows)
        if complete:
            with (stage / "meta.tsv").open("w", newline="", encoding="utf-8") as fh:
                writer = csv.DictWriter(fh, rows[0], delimiter="\t")
                writer.writeheader()
                writer.writerows(rows)
        else:
            # Partial results are not eligible observations for the scorer.
            for artifact in stage.glob("*.md"):
                artifact.unlink()
        manifest = dict(commit=head, item=item, complete=complete, runs=rows)
        (stage / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
        # A concurrent publisher always leaves a nonempty directory; rename cannot replace it.
        stage.rename(out)
        print(f"{count}/{len(rows)}, {'complete' if complete else 'incomplete'}: {out}")
        return complete


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("item", choices=[*COUNTS, "S1"])
    args = parser.parse_args()
    dirname = os.getenv("OUTDIR", args.item)
    if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_.-]*", dirname):
        parser.error("OUTDIR must be a directory name")
    try:
        ok = run_batch(args.item, ROOT / "evals/runs" / dirname)
    except FileExistsError:
        parser.exit(2, "Destination exists. Set OUTDIR to a fresh batch name.\n")
    raise SystemExit(0 if ok else 1)
