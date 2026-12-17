"""Exercise the real batch runner with an isolated repository and fake CLI."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from run import run_batch, prompts, COUNTS

FAKE = """
import json, pathlib, re, sys
mode, prompt = sys.argv[1], sys.argv[3]
target = pathlib.Path(re.search(r'runs/R1/[0-9]+[.]md', prompt)[0])
target.with_name('unrelated.md').write_text('wrong')
if target.stem == '3':
    if mode == 'exit': sys.exit(7)
    if mode == 'json': print('{'); sys.exit()
    if mode == 'missing': print(json.dumps({'subtype':'success'})); sys.exit()
    if mode == 'error_result': target.write_text('partial'); print(json.dumps({'subtype':'error_during_execution'})); sys.exit()
target.write_text('report ' + target.stem)
print(json.dumps({'subtype':'success'}))
"""

class BatchTest(unittest.TestCase):
    def test_batch(self):
        for item, count in {**COUNTS, "S1": 2}.items():
            self.assertEqual(len(prompts(item)), count)
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            repo = root / "repo"
            subprocess.run(["git", "init", "-q", repo], check=True)
            subprocess.run(["git", "-C", repo, "-c", "user.name=test", "-c",
                            "user.email=t@example.org", "commit", "-qm", "seed", "--allow-empty"], check=True)
            fake = root / "agent.py"
            fake.write_text(FAKE)
            for mode in ("success", "exit", "json", "missing", "error_result"):
                out = root / mode
                ok = run_batch("R1", out, repo, (sys.executable, str(fake), mode))
                self.assertEqual(ok, mode == "success")
                rows = json.loads((out / "manifest.json").read_text())["runs"]
                self.assertEqual([r["run"] for r in rows if "error" in r], [] if ok else ["3"])
                self.assertEqual(len(list(out.glob("*.md"))), 5 if ok else 0)
                if ok:
                    self.assertEqual((out / "3.md").read_text(), "report 3")
            with self.assertRaises(FileExistsError):
                run_batch("R1", root / "success", repo, (sys.executable, str(fake), "exit"))

if __name__ == "__main__":
    unittest.main()
