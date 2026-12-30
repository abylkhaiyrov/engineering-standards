import json
import sys
from pathlib import Path

BENCHMARKS = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BENCHMARKS))

FINDING = {"file": "app.py", "line": 5, "category": "sql-injection", "severity": "critical", "explanation": "x"}


def write(root: Path, files: dict) -> None:
    for name, content in files.items():
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content if isinstance(content, str) else json.dumps(content), encoding="utf-8")


def review_case(root: Path, case_id: str = "planted", defects=None, **overrides) -> Path:
    if defects is None:
        defects = [{"category": "sql-injection", "locations": [{"file": "app.py", "lines": [5, 6]}]}]
    meta = {"id": case_id, "type": "review", "language": "python", "difficulty": "easy", "holdout": False,
            "task": "Review the source code in this directory.", **overrides}
    write(root / case_id, {"case.json": meta, "expected.json": {"defects": defects},
                           "workspace/app.py": "".join(f"value_{n} = {n}\n" for n in range(20))})
    return root / case_id


def change_case(root: Path, case_id: str = "double", **overrides) -> Path:
    meta = {"id": case_id, "type": "change", "language": "python", "difficulty": "easy", "holdout": True,
            "task": "Make double return twice the value.", "tests": ["test_doubles", "test_rejects_text"], **overrides}
    write(root / case_id, {
        "case.json": meta,
        "workspace/app.py": "def double(value):\n    return value\n",
        "solution/app.py": "def double(value):\n    if isinstance(value, str):\n        raise TypeError\n    return value * 2\n",
        "hidden-tests/test_hidden.py": (
            "import unittest\nfrom app import double\n\n\nclass T(unittest.TestCase):\n"
            "    def test_doubles(self):\n        self.assertEqual(double(2), 4)\n\n"
            "    def test_rejects_text(self):\n        with self.assertRaises(TypeError):\n            double('a')\n"),
    })
    return root / case_id
