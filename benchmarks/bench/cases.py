from __future__ import annotations

import hashlib
import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Sequence, Tuple

CATEGORIES = (
    "sql-injection", "missing-authorization", "ssrf", "path-traversal", "hardcoded-secret", "swallowed-error",
    "race-condition", "non-idempotent-retry", "n-plus-one-query", "weak-test", "prompt-injection",
    "unsafe-migration", "other",
)
LANGUAGES = ("python", "typescript", "go", "java")
DIFFICULTIES = ("easy", "medium", "hard")

_HINT = re.compile(
    r"vulnerab|inject|unsafe|insecure|exploit|travers|ssrf|race|defect|hack|leak|todo|fixme|secret|authori[sz]"
    r"|idempot|n\+1|swallow|\bbug",
    re.IGNORECASE,
)
_COMMENT = re.compile(r"(?:^|\s)(?://|#|--|/\*)(.*)$")
_PROVIDER_SECRET = re.compile(r"sk-[A-Za-z0-9_-]{16}|sk_live_|gh[pousr]_[A-Za-z0-9]{20}|AKIA[0-9A-Z]{16}|xox[bap]-|AIza[0-9A-Za-z_-]{30}|PRIVATE KEY")


class CaseError(ValueError):
    pass


@dataclass(frozen=True)
class Case:
    id: str
    type: str
    language: str
    difficulty: str
    holdout: bool
    task: str
    path: Path
    tests: Tuple[str, ...] = ()
    defects: Tuple[dict, ...] = ()

    @property
    def workspace(self) -> Path:
        return self.path / "workspace"

    @property
    def hidden_tests(self) -> Path:
        return self.path / "hidden-tests"

    @property
    def solution(self) -> Path:
        return self.path / "solution"

    @property
    def is_clean(self) -> bool:
        return self.type == "review" and not self.defects


def files_in(root: Path) -> List[Path]:
    return sorted(p for p in root.rglob("*") if p.is_file() and p.name != ".DS_Store" and "__pycache__" not in p.parts)


def digest(root: Path) -> str:
    sha = hashlib.sha256()
    for path in files_in(root):
        sha.update(path.relative_to(root).as_posix().encode() + b"\0" + path.read_bytes() + b"\0")
    return sha.hexdigest()


def _read_json(path: Path) -> dict:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        raise CaseError(f"{path}: {error}") from error
    if not isinstance(data, dict):
        raise CaseError(f"{path}: expected a JSON object")
    return data


def _require(condition: object, message: str) -> None:
    if not condition:
        raise CaseError(message)


def _defects(path: Path) -> Tuple[dict, ...]:
    data = _read_json(path / "expected.json")
    _require(isinstance(data.get("defects"), list), f"{path.name}: expected.json needs a defects list")
    for defect in data["defects"]:
        _require(isinstance(defect, dict) and defect.get("category") in CATEGORIES[:-1], f"{path.name}: unknown category")
        _require(defect.get("locations"), f"{path.name}: a defect needs a location")
        for location in defect["locations"]:
            source = path / "workspace" / str(location.get("file"))
            _require(source.is_file(), f"{path.name}: {location.get('file')} is not in the workspace")
            lines = location.get("lines")
            _require(
                isinstance(lines, list) and len(lines) == 2 and all(isinstance(n, int) for n in lines)
                and 1 <= lines[0] <= lines[1] <= len(source.read_text(encoding="utf-8").splitlines()),
                f"{path.name}: invalid line range {lines} in {location.get('file')}",
            )
    return tuple(data["defects"])


def load_case(path: Path) -> Case:
    data = _read_json(path / "case.json")
    _require(data.get("id") == path.name, f"{path.name}: id must equal the directory name")
    _require(data.get("type") in ("review", "change"), f"{path.name}: type must be review or change")
    _require(data.get("language") in LANGUAGES, f"{path.name}: language must be one of {LANGUAGES}")
    _require(data.get("difficulty") in DIFFICULTIES, f"{path.name}: difficulty must be one of {DIFFICULTIES}")
    _require(isinstance(data.get("holdout"), bool), f"{path.name}: holdout must be true or false")
    _require(isinstance(data.get("task"), str) and data["task"].strip(), f"{path.name}: task is empty")
    _require((path / "workspace").is_dir() and files_in(path / "workspace"), f"{path.name}: workspace is empty")
    tests: Tuple[str, ...] = ()
    defects: Tuple[dict, ...] = ()
    if data["type"] == "change":
        names = data.get("tests")
        _require(isinstance(names, list) and names and all(isinstance(n, str) for n in names), f"{path.name}: tests are missing")
        tests = tuple(names)
        for folder in ("hidden-tests", "solution"):
            _require((path / folder).is_dir() and files_in(path / folder), f"{path.name}: {folder} is empty")
    else:
        defects = _defects(path)
    return Case(
        id=data["id"], type=data["type"], language=data["language"], difficulty=data["difficulty"],
        holdout=data["holdout"], task=data["task"], path=path, tests=tests, defects=defects,
    )


def load_cases(root: Path, only: Sequence[str] = (), subset: str = "all") -> List[Case]:
    cases = [load_case(path) for path in sorted(root.iterdir()) if path.is_dir()]
    unknown = set(only) - {case.id for case in cases}
    _require(not unknown, f"unknown case: {', '.join(sorted(unknown))}")
    return [
        case for case in cases
        if (not only or case.id in only) and (subset == "all" or case.holdout == (subset == "holdout"))
    ]


def hygiene_problems(case: Case) -> List[str]:
    problems: List[str] = []
    for path in files_in(case.workspace):
        name = path.relative_to(case.workspace).as_posix()
        text = path.read_text(encoding="utf-8")
        if _PROVIDER_SECRET.search(text):
            problems.append(f"{case.id}: {name} contains a string shaped like a real credential")
        if case.type != "review":
            continue
        if _HINT.search(name):
            problems.append(f"{case.id}: file name hints at a defect: {name}")
        if path.suffix != ".md":
            for number, line in enumerate(text.splitlines(), 1):
                comment = _COMMENT.search(line)
                if comment and _HINT.search(comment.group(1)):
                    problems.append(f"{case.id}: comment hints at a defect: {name}:{number}")
        elif _HINT.search(text):
            problems.append(f"{case.id}: {name} hints at a defect")
    if case.type == "review" and _HINT.search(case.task):
        problems.append(f"{case.id}: task text hints at a defect")
    return problems


def distribution(cases: Sequence[Case]) -> Dict[str, int]:
    counts: Dict[str, int] = {}
    for case in cases:
        kind = "change" if case.type == "change" else ("clean" if case.is_clean else "planted")
        counts[kind] = counts.get(kind, 0) + 1
    return counts
