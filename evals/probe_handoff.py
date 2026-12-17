"""Small offline-evidence probes. Inspect responses; this is not an accuracy grader."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import subprocess

from replay_routes import ask, SKILLS_DIR

PAPER = ("Complete fictional research note: Forty teams each answered one survey in May. "
         "Access to coaching and missed deadlines were recorded at the same interview. "
         "Teams with coaching reported 30% fewer missed deadlines. Group sizes, raw counts, "
         "and prior histories were not recorded. The authors report an association.")
ARTICLE = ("Complete fictional article: 'Coaching prevents missed deadlines'. A survey "
           "found teams with coaching had 30% fewer missed deadlines. Buy coaching to prevent delays.")


def probe(ref):
    def skill(name):
        p = SKILLS_DIR / name / "SKILL.md"
        if ref == "worktree":
            return p.read_text(encoding="utf-8")
        return subprocess.check_output(["git", "show", f"{ref}:.claude/skills/{name}/SKILL.md"],
                                       cwd=SKILLS_DIR, encoding="utf-8")

    def verdict(name, packet):
        return ask(skill(name) + "\n\nClosed fictional exercise; only the full supplied texts exist. "
                   "Give a concise judgment on what the supplied evidence supports.\n" + packet)

    investigation = verdict("investigative-reasoning", PAPER + "\n" + ARTICLE)
    paper = verdict("peer-review", PAPER)
    article = verdict("journalistic-article-review", ARTICLE + "\nUnderlying note: " + PAPER
                      + "\nSpecialist assessment of that note: " + paper[0])
    return {"ref": ref, "investigation": investigation, "paper": paper, "article": article}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("baseline", help="git ref for comparison")
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(2) as pool:
        results = list(pool.map(probe, [args.baseline, "worktree"]))
    with args.output.open("x", encoding="utf-8") as fh:
        json.dump(results, fh, ensure_ascii=False, indent=2)
