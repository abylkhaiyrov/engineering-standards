#!/usr/bin/env python3
"""Compare what agents did with and without the skill, from raw logs of development cases."""
from __future__ import annotations

import argparse
import json
import re
import statistics
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Dict, List, Optional

BENCHMARKS = Path(__file__).resolve().parent
sys.path.insert(0, str(BENCHMARKS))

from bench import grading, records, report, sandbox, toolchains  # noqa: E402
from bench.cases import load_cases  # noqa: E402

SKILL = "skills/engineering-standards"
_TEST_RUN = re.compile(r"\bgo test\b|\bnode\b[^|;&]*--test|\bunittest\b|\bpytest\b|\bjava\b[^|;&]*Test\b")
_CHECK = re.compile(r"\bgofmt\b|\bgo vet\b|\btsc\b|\beslint\b|\bruff\b|\bflake8\b|-Xlint|\bmypy\b|--check\b")
_MISSING_TEST = re.compile(r"\b(no|without|lacks?|missing) (unit |end-to-end )?tests?\b|no test files|untested|has no tests", re.I)


def _text(content: object) -> str:
    if isinstance(content, list):
        return "\n".join(_text(part.get("text", "")) if isinstance(part, dict) else _text(part) for part in content)
    return content if isinstance(content, str) else ""


def marker(text: str) -> Optional[str]:
    """The longest line of a file: if it shows up in tool output, the agent read the file."""
    # Claude Code drops the frontmatter when it loads a skill.
    lines = [line.strip() for line in re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S).splitlines()]
    longest = max(lines, key=len, default="")
    return longest if len(longest) >= 30 else None


def behaviour(log: str, markers: Dict[str, str]) -> dict:
    """What one run did. Reads Claude Code stream-json and Codex exec --json."""
    commands: List[str] = []
    outputs: List[str] = []
    said: List[str] = []
    before_edit: List[str] = []
    final, turns, edited = "", 0, False
    for line in log.splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        item = event.get("item") or {}
        message = event.get("message")
        content = message.get("content") if isinstance(message, dict) else None
        if event.get("type") == "item.completed":
            turns += 1
            if item.get("type") == "command_execution":
                commands.append(item.get("command", ""))
                outputs.append(item.get("aggregated_output", ""))
            elif item.get("type") == "file_change":
                edited = True
            elif item.get("type") == "agent_message":
                final = item.get("text", "")
                said.append(final)
                if not edited:
                    before_edit.append(final)
        elif isinstance(content, list):
            for block in content:
                if block.get("type") == "tool_use":
                    if block["name"] == "Bash":
                        commands.append(block["input"].get("command", ""))
                    edited = edited or block["name"] in ("Edit", "Write")
                elif block.get("type") == "tool_result":
                    outputs.append(_text(block.get("content")))
                elif block.get("type") == "text":
                    if event.get("type") == "assistant":
                        said.append(block["text"])
                        if not edited:
                            before_edit.append(block["text"])
                    else:
                        outputs.append(block["text"])
        elif event.get("type") == "result":
            final, turns = event.get("result") or "", event.get("num_turns", 0)
    seen = "\n".join(outputs)
    return {
        "turns": turns,
        "commands": len(commands),
        "files": sorted(name for name, line in markers.items() if line in seen),
        "test_runs": sum(bool(_TEST_RUN.search(c)) for c in commands),
        "checks": sum(bool(_CHECK.search(c)) for c in commands),
        "output_chars": len(seen),
        "words_before_edit": sum(len(text.split()) for text in before_edit) if edited else 0,
        "final_words": len(final.split()),
    }


def _git(*arguments: str) -> str:
    return subprocess.run(["git", "-C", str(BENCHMARKS.parent), *arguments], capture_output=True, text=True,
                          check=True).stdout


def _skill_markers(results: Path) -> Dict[str, Optional[str]]:
    """Markers of the skill as it was when the runs were made, not as it is now."""
    commit = json.loads((results / "frozen.json").read_text(encoding="utf-8"))["skill_commit"]
    names = _git("ls-tree", "-r", "--name-only", commit, "--", SKILL).split()
    return {Path(name).name: marker(_git("show", f"{commit}:{name}")) for name in names if name.endswith(".md")}


def _file_marker(path: Path) -> Optional[str]:
    try:
        return marker(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError):
        return None


def _runs(results: Path, cases: Path) -> List[dict]:
    references = _skill_markers(results)
    runs = []
    for record in records.load(results):
        if record["holdout"] or record["superseded"]:
            continue
        workspace = cases / record["case"] / "workspace"
        own = {f"ws:{p.name}": _file_marker(p) for p in workspace.rglob("*") if p.is_file()}
        markers = {name: line for name, line in {**references, **own}.items() if line}
        log = results / record["agent"] / record["case"] / f"{record['condition']}-{record['run']}" / "output.jsonl"
        if not log.is_file():
            raise ValueError(f"raw log missing: {log}; extract the archive first")
        run = behaviour(log.read_text(encoding="utf-8"), markers)
        grade = record["grade"]
        findings = [*grade.get("manual", []), *grade.get("false_positives", [])]
        runs.append({
            **record, **run,
            "workspace_files": sum(name.startswith("ws:") for name in run["files"]),
            "references": [name for name in run["files"] if not name.startswith("ws:")],
            "test_lines": record.get("test_lines_added", 0),
            "findings": len(findings) + grade.get("found", 0),
            "missing_test_findings": sum(bool(_MISSING_TEST.search(f["explanation"])) for f in findings),
        })
    return runs


MEASURES = {
    "review": [
        ("Turns or actions", "turns"), ("Shell commands", "commands"), ("Workspace files read", "workspace_files"),
        ("Tool output read, chars", "output_chars"), ("Test or check runs", "test_runs"),
        ("Findings reported", "findings"), ("Findings about missing tests", "missing_test_findings"),
        ("Final answer, words", "final_words"), ("Input tokens", "input"), ("Output tokens", "output"),
    ],
    "change": [
        ("Turns or actions", "turns"), ("Shell commands", "commands"), ("Workspace files read", "workspace_files"),
        ("Tool output read, chars", "output_chars"), ("Test runs", "test_runs"), ("Format or lint runs", "checks"),
        ("Test lines added", "test_lines"), ("Words said before the first edit", "words_before_edit"),
        ("Final answer, words", "final_words"), ("Input tokens", "input"), ("Output tokens", "output"),
    ],
}


def render(runs: List[dict]) -> str:
    agents = sorted({r["agent"] for r in runs})
    parts = [f"Development cases only: {len({r['case'] for r in runs})} cases, {len(runs)} runs. Means per run."]
    for kind, measures in MEASURES.items():
        header = [kind.capitalize(), *(f"{a} {c}" for a in agents for c in report.CONDITIONS)]
        groups = [[r for r in runs if r["agent"] == a and r["condition"] == c and r["type"] == kind]
                  for a in agents for c in report.CONDITIONS]
        rows = []
        for label, key in measures:
            values = [[r["usage"][key] if key in ("input", "output") else r[key] for r in group
                       if r["usage"] or key not in ("input", "output")] for group in groups]
            rows.append([label, *(f"{statistics.mean(v):.1f}" if v and statistics.mean(v) < 20 else
                                  f"{statistics.mean(v):.0f}" if v else None for v in values)])
        parts += ["", f"### {kind.capitalize()} runs", "", report._table(header, rows)]
    names = sorted({name for r in runs for name in r["references"]})
    rows = []
    for name in names:
        cells = [name]
        for agent in agents:
            for kind in MEASURES:
                group = [r for r in runs if r["agent"] == agent and r["type"] == kind and r["condition"] == "skill"]
                cells.append(f"{sum(name in r['references'] for r in group)}/{len(group)}")
        rows.append(cells)
    parts += ["", "### Skill files read, runs with the skill", "",
              report._table(["File", *(f"{a} {k}" for a in agents for k in MEASURES)], rows)]
    return "\n".join(parts) + "\n"


def broken_versions(results: Path, cases_dir: Path) -> str:
    """How many broken versions the tests written in each change run would have caught."""
    cases = {case.id: case for case in load_cases(cases_dir)}
    tools = toolchains.detect()
    groups: Dict[tuple, List[dict]] = {}
    for record in records.load(results):
        if record["holdout"] or record["superseded"] or record["type"] != "change":
            continue
        run = results / record["agent"] / record["case"] / f"{record['condition']}-{record['run']}"
        deleted = json.loads((run / "meta.json").read_text(encoding="utf-8"))["deleted"]
        with tempfile.TemporaryDirectory(prefix="g-") as scratch:
            graded = grading.grade_agent_tests(
                cases[record["case"]], run / "changed", deleted, Path(scratch).resolve(), tools,
                sandboxed=sandbox.available())
        groups.setdefault((record["agent"], record["condition"]), []).append(graded)
    rows = [[
        f"{agent} {condition}",
        report.share(sum(len(g["caught"]) for g in group), sum(g["total"] for g in group)),
        f"{sum(not g['test_files'] for g in group)}/{len(group)}",
        f"{sum(bool(g['test_files']) and not g['valid'] for g in group)}/{len(group)}",
    ] for (agent, condition), group in sorted(groups.items())]
    return report._table(
        ["Runs", "Broken versions caught", "Runs without new tests", "Tests failing on correct code"], rows) + "\n"


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results", type=Path, default=BENCHMARKS / "results/full")
    parser.add_argument("--cases-dir", type=Path, default=BENCHMARKS / "cases")
    parser.add_argument("--broken", action="store_true",
                        help="run the agents' tests against the broken versions (needs the toolchains)")
    args = parser.parse_args(argv)
    if args.broken:
        print(broken_versions(args.results, args.cases_dir), end="")
    else:
        print(render(_runs(args.results, args.cases_dir)), end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
