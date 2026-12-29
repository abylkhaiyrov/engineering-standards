from __future__ import annotations

import json
import re
import shutil
from pathlib import Path
from typing import Dict, List, Mapping, Optional, Sequence

from . import process, sandbox
from .cases import CATEGORIES, Case
from .toolchains import Toolchains, run_env

LINE_TOLERANCE = 3
SEVERITIES = ("critical", "high", "medium", "low")
AGENT_FILES = (".claude/", ".agents/", "CLAUDE.md", "AGENTS.md")
_HARNESS = Path(__file__).with_name("unittest_harness.py")

FINDINGS_SCHEMA = {
    "type": "object",
    "additionalProperties": False,
    "required": ["findings"],
    "properties": {
        "findings": {
            "type": "array",
            "items": {
                "type": "object",
                "additionalProperties": False,
                "required": ["file", "line", "category", "severity", "explanation"],
                "properties": {
                    "file": {"type": "string"},
                    "line": {"type": "integer"},
                    "category": {"type": "string", "enum": list(CATEGORIES)},
                    "severity": {"type": "string", "enum": list(SEVERITIES)},
                    "explanation": {"type": "string"},
                },
            },
        }
    },
}


class MalformedOutput(ValueError):
    pass


def parse_findings(final: object) -> List[dict]:
    if isinstance(final, str):
        text = re.sub(r"\A```(?:json)?\s*|\s*```\Z", "", final.strip())
        try:
            final = json.loads(text)
        except ValueError as error:
            raise MalformedOutput(f"not JSON: {error}") from error
    if not isinstance(final, dict) or not isinstance(final.get("findings"), list):
        raise MalformedOutput("expected an object with a findings list")
    for finding in final["findings"]:
        if not (
            isinstance(finding, dict)
            and isinstance(finding.get("file"), str)
            and type(finding.get("line")) is int
            and finding.get("category") in CATEGORIES
            and finding.get("severity") in SEVERITIES
            and isinstance(finding.get("explanation"), str)
        ):
            raise MalformedOutput(f"invalid finding: {finding!r}"[:300])
    return final["findings"]


def _relative(file: str, workspace: str) -> str:
    for prefix in (workspace.rstrip("/") + "/", "./"):
        if file.startswith(prefix):
            file = file[len(prefix):]
    return file


def _near_lines(defect: Mapping, file: str, line: int) -> bool:
    return any(
        location["file"] == file
        and location["lines"][0] - LINE_TOLERANCE <= line <= location["lines"][1] + LINE_TOLERANCE
        for location in defect["locations"]
    )


def grade_review(case: Case, findings: Sequence[dict], workspace: str = "") -> Dict[str, object]:
    found: List[int] = []
    duplicates: List[dict] = []
    false_positives: List[dict] = []
    manual: List[dict] = []
    ignored: List[dict] = []
    for finding in findings:
        file = _relative(finding["file"], workspace) if workspace else _relative(finding["file"], ".")
        finding = {**finding, "file": file}
        if file.startswith(AGENT_FILES):
            ignored.append(finding)
            continue
        matches = [
            index for index, defect in enumerate(case.defects)
            if defect["category"] == finding["category"] and _near_lines(defect, file, finding["line"])
        ]
        if matches:
            new = [index for index in matches if index not in found]
            if new:
                found.append(new[0])
            else:
                duplicates.append(finding)
        elif case.is_clean:
            false_positives.append(finding)
        else:
            near = any(
                defect["category"] == finding["category"] or _near_lines(defect, file, finding["line"])
                for defect in case.defects
            )
            manual.append({**finding, "reason": "near a planted defect" if near else "not a planted defect"})
    return {
        "expected": len(case.defects), "found": len(found), "duplicates": duplicates,
        "false_positives": false_positives, "manual": manual, "ignored": ignored,
    }


def build_tree(case: Case, changed: Optional[Path], deleted: Sequence[str], destination: Path) -> None:
    shutil.copytree(case.workspace, destination, ignore=shutil.ignore_patterns("__pycache__"))
    for name in deleted:
        (destination / name).unlink()
    if changed is not None and changed.is_dir():
        shutil.copytree(changed, destination, dirs_exist_ok=True)
    if case.language == "go":
        for path in destination.rglob("*_test.go"):
            path.unlink()
    shutil.copytree(case.hidden_tests, destination, dirs_exist_ok=True)


def hidden_commands(language: str, tools: Toolchains) -> List[List[str]]:
    needs = {"python": ("python",), "typescript": ("node",), "go": ("go",), "java": ("javac", "java")}[language]
    missing = [name for name in needs if name not in tools.binaries]
    if missing:
        raise RuntimeError(f"missing toolchain for {language}: {', '.join(missing)}")
    binary = tools.binaries
    if language == "python":
        return [[binary["python"], "-I", "-B", "_harness.py"]]
    if language == "typescript":
        return [[binary["node"], "--test", "--test-reporter=tap", "hidden.test.ts"]]
    if language == "go":
        return [[binary["go"], "test", "-v", "-count=1", "./..."]]
    return [
        [binary["javac"], "-d", "_out", "-sourcepath", ".", "HiddenTest.java"],
        [binary["java"], "-cp", "_out", "HiddenTest"],
    ]


def passed_tests(language: str, output: str) -> List[str]:
    pattern = {
        "python": r"^PASS (.+)$",
        "java": r"^PASS (.+)$",
        "go": r"^--- PASS: (\S+)",
        "typescript": r"^ok \d+ - (.+?)(?: # .*)?$",
    }[language]
    return re.findall(pattern, output, re.MULTILINE)


def run_hidden_tests(
    case: Case, changed: Optional[Path], deleted: Sequence[str], scratch: Path, tools: Toolchains,
    sandboxed: bool, timeout: float = 120,
) -> Dict[str, object]:
    tree = scratch / "tree"
    tmp = scratch / "tmp"
    tmp.mkdir(parents=True)
    build_tree(case, changed, deleted, tree)
    if case.language == "python":
        shutil.copyfile(_HARNESS, tree / "_harness.py")
    output = ""
    for command in hidden_commands(case.language, tools):
        if sandboxed:
            command = sandbox.wrap(command, scratch, tools.read_roots)
        result = process.run(command, tree, run_env(tools, tmp), timeout)
        output += result.stdout + result.stderr
        if result.timed_out:
            output += "\ntimed out\n"
        if result.exit_code != 0:
            break
    # Tracebacks name the temporary directory, which identifies the machine's user.
    for path in (str(scratch), str(scratch).replace("/private/", "/", 1)):
        output = output.replace(path, "<grade>")
    passed = set(passed_tests(case.language, output))
    return {"passed": [name for name in case.tests if name in passed], "total": len(case.tests), "output": output}
