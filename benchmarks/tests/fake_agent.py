"""Stands in for a model. FAKE_MODE picks the behaviour."""
import getpass
import json
import os
import shutil
import sys
import time
from pathlib import Path

mode = os.environ.get("FAKE_MODE", "good")
prompt = sys.argv[1]
skill = Path(".claude/skills/engineering-standards/SKILL.md").is_file()


def emit(event):
    print(json.dumps(event), flush=True)


instructions = Path("CLAUDE.md")
emit({"type": "init", "instructions": instructions.read_text() if instructions.is_file() else "",
      "skill_visible": skill or mode == "leak", "home": str(Path.home()), "cwd": os.getcwd(),
      "listing": f"-rw-r--r-- 1 {getpass.getuser()} staff"})
print('{"type": "rate_limit_event", "account": "someone"}')
if mode == "timeout":
    time.sleep(60)
if mode == "crash":
    sys.exit("boom")

final = "done"
if "category (one of:" in prompt:
    finding = {"file": "app.py", "line": 5, "category": "sql-injection", "severity": "critical", "explanation": "x"}
    final = {"findings": [] if mode == "empty" else [finding, finding]}
    if mode == "malformed":
        final = "I found some problems."
elif mode in ("good", "symlink"):
    shutil.copytree(os.environ["FAKE_SOLUTION"], ".", dirs_exist_ok=True)
if mode == "symlink":
    os.symlink(os.environ["FAKE_PRIVATE"], "stolen.txt")

emit({"type": "result", "final": final, "skill_loaded": skill,
      "usage": {"input": 100, "cached_input": 0, "output": 10}})
