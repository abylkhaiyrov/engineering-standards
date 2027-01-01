from __future__ import annotations

import json
import re
import shutil
from pathlib import Path
from typing import Dict, List, Mapping, Optional, Sequence, Tuple

from . import process, sandbox
from .cases import CATEGORIES, Case, CaseError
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


def _describes(defect: Mapping, finding: Mapping) -> bool:
    if finding["category"] not in defect["categories"]:
        return False
    return not defect.get("keywords") or bool(re.search(defect["keywords"], finding["explanation"], re.IGNORECASE))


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
            if _describes(defect, finding) and _near_lines(defect, file, finding["line"])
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
                finding["category"] in defect["categories"] or _near_lines(defect, file, finding["line"])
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


TEST_FILE = re.compile(
    r"(^|/)(test_[^/]*\.py|[^/]*_test\.py|[^/]*\.(test|spec)\.ts|[^/]*_test\.go|[^/]*Tests?\.java)$"
    r"|(^|/)(tests?|testdata|__tests__)/")
_SUITE = Path(__file__).with_name("suite_harness.py")


def solved_tree(case: Case, destination: Path) -> None:
    shutil.copytree(case.workspace, destination, ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copytree(case.solution, destination, dirs_exist_ok=True, ignore=shutil.ignore_patterns("__pycache__"))


def break_tree(case_id: str, version: Mapping, tree: Path) -> None:
    for edit in version["edits"]:
        path = tree / edit["file"]
        text = path.read_text(encoding="utf-8") if path.is_file() else ""
        if text.count(edit["old"]) != 1:
            raise CaseError(f"{case_id}: broken version {version['name']}: old text must occur once in {edit['file']}")
        path.write_text(text.replace(edit["old"], edit["new"]), encoding="utf-8")


def _suite_commands(language: str, tree: Path, tools: Toolchains) -> List[List[str]]:
    """Every test file in the tree, however the agent named its folders."""
    hidden_commands(language, tools)  # fails early on a missing toolchain
    binary = tools.binaries
    tests = sorted(p.relative_to(tree).as_posix() for p in tree.rglob("*") if p.is_file() and TEST_FILE.search(
        p.relative_to(tree).as_posix()) and "__pycache__" not in p.parts)
    if language == "python":
        files = [name for name in tests if name.endswith(".py") and Path(name).name != "__init__.py"]
        return [[binary["python"], "-I", "-B", "_suite.py", *files]] if files else []
    if language == "typescript":
        files = [name for name in tests if name.endswith(".test.ts") or name.endswith(".spec.ts")]
        return [[binary["node"], "--test", *files]] if files else []
    if language == "go":
        return [[binary["go"], "test", "-count=1", "-timeout", "60s", "./..."]]
    files = [name for name in tests if re.search(r"Tests?\.java$", name)]
    if not files:
        return []
    sources = sorted(p.relative_to(tree).as_posix() for p in tree.rglob("*.java"))
    commands = [[binary["javac"], "-d", "_out", *sources]]
    for name in files:
        package = re.search(r"^\s*package\s+([\w.]+)\s*;", (tree / name).read_text(encoding="utf-8"), re.M)
        main = f"{package.group(1)}.{Path(name).stem}" if package else Path(name).stem
        commands.append([binary["java"], "-ea", "-cp", "_out", main])
    return commands


def grade_agent_tests(
    case: Case, changed: Optional[Path], deleted: Sequence[str], scratch: Path, tools: Toolchains,
    sandboxed: bool, timeout: float = 120, loopback: bool = False,
) -> Dict[str, object]:
    """Run the agent's tests against the correct solution and against each broken version of it."""
    written = sorted(
        p.relative_to(changed).as_posix() for p in changed.rglob("*")
        if p.is_file() and TEST_FILE.search(p.relative_to(changed).as_posix())
    ) if changed is not None and changed.is_dir() else []

    def passes(label: str, version: Optional[Mapping]) -> Tuple[bool, str]:
        tree = scratch / label / "tree"
        tmp = scratch / label / "tmp"
        tmp.mkdir(parents=True)
        solved_tree(case, tree)
        if version:
            break_tree(case.id, version, tree)
        for name in deleted:
            if TEST_FILE.search(name) and (tree / name).is_file():
                (tree / name).unlink()
        for name in written:
            (tree / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(changed / name, tree / name)
        if case.language == "python":
            shutil.copyfile(_SUITE, tree / "_suite.py")
        output = ""
        for command in _suite_commands(case.language, tree, tools):
            if sandboxed:
                command = sandbox.wrap(command, scratch / label, tools.read_roots, loopback)
            result = process.run(command, tree, run_env(tools, tmp), timeout)
            output += result.stdout + result.stderr
            if result.exit_code != 0:
                return False, output
        return True, output

    valid, output = passes("correct", None)
    for path in (str(scratch), str(scratch).replace("/private/", "/", 1)):
        output = output.replace(path, "<grade>")
    caught = []
    if valid and written:
        caught = [v["name"] for i, v in enumerate(case.mutants) if not passes(f"broken{i}", v)[0]]
    return {
        "valid": valid, "caught": caught, "total": len(case.mutants), "test_files": written,
        "output": "" if valid else output[-4000:],
    }
