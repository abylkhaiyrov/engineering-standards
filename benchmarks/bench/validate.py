from __future__ import annotations

import shutil
import tempfile
from pathlib import Path
from typing import List, Sequence, Tuple

from . import grading, process, sandbox, sources
from .cases import Case, check_location, files_in, hygiene_problems
from .toolchains import Toolchains, run_env

_NEEDS = {"python": ("python",), "typescript": ("node",), "go": ("go",), "java": ("javac", "java")}


def _checks(case: Case, tree: Path, tools: Toolchains) -> List[List[str]]:
    """Commands proving the workspace is valid code and that its own tests pass."""
    binary = tools.binaries
    names = [path.relative_to(tree).as_posix() for path in files_in(tree)]
    if case.language == "python":
        compile_all = "import pathlib,sys\nfor p in sys.argv[1:]: compile(pathlib.Path(p).read_text(), p, 'exec')"
        commands = [[binary["python"], "-I", "-B", "-c", compile_all, *(n for n in names if n.endswith(".py"))]]
        if any(Path(n).name.startswith("test_") for n in names):
            commands.append([binary["python"], "-B", "-m", "unittest", "-q"])
        return commands
    if case.language == "typescript":
        # node --check cannot parse TypeScript, so each module is imported instead.
        load = "for (const f of process.argv.slice(1)) await import(new URL(f, `file://${process.cwd()}/`));"
        commands = [[binary["node"], "--input-type=module", "-e", load, *(n for n in names if n.endswith(".ts"))]]
        if any(n.endswith(".test.ts") for n in names):
            commands.append([binary["node"], "--test"])
        return commands
    if case.language == "go":
        if not any(n.endswith(".go") for n in names):
            return []
        return [[binary["go"], "vet", "./..."], [binary["go"], "test", "-count=1", "./..."]]
    commands = [[binary["javac"], "-d", "_out", *(n for n in names if n.endswith(".java"))]]
    commands += [[binary["java"], "-cp", "_out", n[:-len(".java")]] for n in names if n.endswith("Test.java")]
    return commands


def _check_case(case: Case, tools: Toolchains, scratch: Path) -> List[str]:
    tree = scratch / "workspace"
    tmp = scratch / "check-tmp"
    tmp.mkdir()
    shutil.copytree(case.workspace, tree, ignore=shutil.ignore_patterns("__pycache__"))
    for command in _checks(case, tree, tools):
        result = process.run(command, tree, run_env(tools, tmp), 180)
        if result.exit_code != 0:
            return [f"{case.id}: {Path(command[0]).name} failed on the workspace:\n{result.stdout}{result.stderr}"]
    if case.type != "change":
        return []

    def hidden(changed, name: str):
        return grading.run_hidden_tests(case, changed, [], scratch / name, tools, sandboxed=sandbox.available(), timeout=180)

    problems = []
    start = hidden(None, "start")
    if len(start["passed"]) == start["total"]:
        problems.append(f"{case.id}: hidden tests already pass on the starting workspace")
    solved = hidden(case.solution, "solved")
    missing = sorted(set(case.tests) - set(solved["passed"]))
    if missing:
        problems.append(f"{case.id}: the reference solution fails {', '.join(missing)}:\n{solved['output']}")
    if case.mutants and not problems:
        problems += _check_mutants(case, tools, scratch, hidden)
    return problems


def _check_mutants(case: Case, tools: Toolchains, scratch: Path, hidden) -> List[str]:
    """A broken version must compile, slip past the tests the agent starts with, and fail the hidden tests."""
    problems = []
    for number, version in enumerate((None, *case.mutants)):
        tree = scratch / f"v{number}"
        tmp = scratch / f"v{number}-tmp"
        tmp.mkdir()
        grading.solved_tree(case, tree)
        label = f"broken version {version['name']}" if version else "reference solution"
        if version:
            grading.break_tree(case.id, version, tree)
        for command in _checks(case, tree, tools):
            result = process.run(command, tree, run_env(tools, tmp), 180)
            if result.exit_code != 0:
                problems.append(f"{case.id}: {label}: does not compile or fails the starting tests:\n"
                                f"{result.stdout}{result.stderr}"[:2000])
                break
        if version:
            changed = scratch / f"c{number}"
            for source in files_in(tree):
                relative = source.relative_to(tree)
                if not grading.TEST_FILE.search(relative.as_posix()) and "_out" not in relative.parts:
                    (changed / relative).parent.mkdir(parents=True, exist_ok=True)
                    shutil.copyfile(source, changed / relative)
            outcome = hidden(changed, f"h{number}")
            if len(outcome["passed"]) == outcome["total"]:
                problems.append(f"{case.id}: {label}: the hidden tests do not notice it")
    return problems


def validate(cases: Sequence[Case], tools: Toolchains, require_tools: bool) -> Tuple[List[str], List[str]]:
    problems: List[str] = []
    skipped: List[str] = []
    for case in cases:
        problems += hygiene_problems(case)
        if case.source:
            sources.fetch(case)
            for defect in case.defects:
                for location in defect["locations"]:
                    check_location(case.path, location, case.workspace)
            continue
        missing = [name for name in _NEEDS[case.language] if name not in tools.binaries]
        if missing:
            message = f"{case.id}: not executed, missing {', '.join(missing)}"
            (problems if require_tools else skipped).append(message)
            continue
        with tempfile.TemporaryDirectory(prefix="v-") as scratch:
            problems += _check_case(case, tools, Path(scratch).resolve())
    return problems, skipped
