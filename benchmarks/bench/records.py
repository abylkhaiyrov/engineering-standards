"""One compact line per run. Raw agent logs stay outside git; reports are built from these lines."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, List

from .grading import TEST_FILE

FILE = "runs.jsonl"
_KEYS = (
    "agent", "agent_version", "model", "models_reported", "effort", "seed", "case", "type", "language", "holdout",
    "clean_case", "case_digest", "condition", "run", "order", "status", "error", "started_at", "duration_s",
    "usage", "cost_usd", "skill_loaded", "skill_commit", "harness",
)


def _short(findings: List[dict]) -> List[dict]:
    return [{**f, "explanation": " ".join(f["explanation"].split())[:200]} for f in findings]


def _test_lines_added(run: Path, changed: List[str], workspace: Path) -> int:
    added = 0
    for name in filter(TEST_FILE.search, changed):
        original = workspace / name
        before = len(original.read_text(encoding="utf-8").splitlines()) if original.is_file() else 0
        added += max(0, len((run / "changed" / name).read_text(encoding="utf-8").splitlines()) - before)
    return added


def _compact(meta_path: Path, superseded: str, cases_dir: Path) -> dict:
    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    grade = json.loads(meta_path.with_name("grade.json").read_text(encoding="utf-8"))
    record = {key: meta.get(key) for key in _KEYS}
    record["superseded"] = superseded or None
    if meta["type"] == "change":
        record["grade"] = {"passed": grade["passed"], "total": grade["total"]}
        if "mutants" in grade:
            record["grade"]["mutants"] = {
                "valid": grade["mutants"]["valid"], "caught": grade["mutants"]["caught"],
                "total": grade["mutants"]["total"], "test_files": len(grade["mutants"]["test_files"]),
            }
        record["test_lines_added"] = _test_lines_added(
            meta_path.parent, meta["changed"], cases_dir / meta["case"] / "workspace")
    else:
        record["grade"] = {
            "found": grade["found"], "expected": grade["expected"], "duplicates": len(grade["duplicates"]),
            # Findings on clean cases are reviewed by hand, so their text is kept whole.
            "false_positives": grade["false_positives"], "manual": _short(grade["manual"]),
            "malformed": grade["malformed"], "workspace_modified": grade["workspace_modified"],
        }
    return record


def load(results: Path) -> List[dict]:
    path = results / FILE
    if not path.is_file():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


def export(results: Path, cases_dir: Path) -> None:
    """Rewrite runs.jsonl from raw records, when there are any."""
    found: Dict[tuple, dict] = {}
    for meta_path in results.glob("*/**/meta.json"):
        parts = meta_path.relative_to(results).parts
        superseded = parts[2] if parts[1] == "superseded" else ""
        record = _compact(meta_path, superseded, cases_dir)
        found[(record["agent"], record["case"], record["condition"], record["run"], superseded)] = record
    if not found:
        return
    if len(found) < len(load(results)):
        raise ValueError(f"raw records are incomplete; {FILE} was left unchanged")
    lines = [json.dumps(found[key], sort_keys=True) for key in sorted(found)]
    (results / FILE).write_text("\n".join(lines) + "\n", encoding="utf-8")
