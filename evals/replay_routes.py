"""Replay the blind routing set against the current descriptions in fresh CLI sessions."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import shutil
import subprocess
import tempfile

from trigger import SETS, SKILLS_DIR, load


def ask(prompt):
    with tempfile.TemporaryDirectory() as work:
        result = subprocess.run(["claude", "-p", "--tools", "", "--strict-mcp-config",
            "--setting-sources", "project", "--disable-slash-commands", "--no-session-persistence",
            "--output-format", "json"], input=prompt, cwd=work, capture_output=True,
            encoding="utf-8", timeout=120)
    if result.returncode:
        raise RuntimeError((result.stderr or result.stdout)[-500:])
    response = json.loads(result.stdout)
    if response.get("is_error") or response.get("subtype") != "success":
        raise RuntimeError("model did not complete successfully")
    return response["result"].strip(), list(response.get("modelUsage", {}))


def replay(item):
    row = {"query": item["query"], "expected": item["should_trigger"]}
    try:
        with tempfile.TemporaryDirectory() as work:
            shutil.copytree(SKILLS_DIR, Path(work) / ".claude/skills")
            proc = subprocess.run(["claude", "-p", "--setting-sources", "project",
                    "--strict-mcp-config", "--no-session-persistence", "--tools", "Skill",
                    "--allowedTools", "Skill", "--max-turns", "1",
                    "--output-format", "stream-json", "--verbose"],
                input=item["query"], cwd=work, capture_output=True, encoding="utf-8", timeout=120)
        events = [json.loads(line) for line in proc.stdout.splitlines() if line.strip()]
        selected = [b["input"]["skill"] for e in events if e.get("type") == "assistant"
                    for b in e["message"]["content"] if b.get("type") == "tool_use" and b["name"] == "Skill"]
        end = next((e for e in reversed(events) if e.get("type") == "result"), {})
        # The turn cap fires after a tool call. Any other failure is not a routing decision.
        if not ((end.get("subtype") == "success" and not proc.returncode and not end.get("is_error"))
                or (end.get("subtype") == "error_max_turns" and selected)):
            raise ValueError(f"CLI exit {proc.returncode}, result {end.get('subtype')}: {proc.stderr[-200:]}")
        row.update(actual=selected[0] if selected else None, selections=selected,
                   models=list(end.get("modelUsage", {})))
        row["match"] = selected == ([row["expected"]] if row["expected"] else [])
    except (ValueError, RuntimeError, OSError, subprocess.SubprocessError) as exc:
        row["error"] = str(exc)
    return row


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--split", choices=SETS, default="tuning")
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("x", encoding="utf-8") as output, ThreadPoolExecutor(4) as pool:
        rows = list(pool.map(replay, load(args.split)))
        json.dump(rows, output, ensure_ascii=False, indent=2)
    print(f"{sum(r.get('match', False) for r in rows)}/{len(rows)} matched; "
          f"{sum('error' in r for r in rows)} execution errors")
    raise SystemExit(0 if all(r.get("match") for r in rows) else 1)
