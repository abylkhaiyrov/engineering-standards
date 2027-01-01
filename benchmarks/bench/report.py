from __future__ import annotations

import json
import statistics
from pathlib import Path
from typing import Callable, Dict, List, Optional, Sequence

from . import criteria
from . import records as compact

CONDITIONS = ("baseline", "skill")
TESTS_PROMPT = "tests-prompt"
NOTICE = "Small sample. No statistical significance or general superiority is claimed."


def load_records(results: Path) -> List[dict]:
    records = []
    for meta_path in sorted(results.glob("*/*/*/meta.json")):
        if meta_path.parts[-3] == "superseded":
            continue
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        meta["grade"] = json.loads(meta_path.with_name("grade.json").read_text(encoding="utf-8"))
        records.append(meta)
    return records


def share(part: int, whole: int) -> str:
    return f"{part}/{whole} ({round(100 * part / whole)}%)" if whole else "-"


def totals(records: Sequence[dict]) -> Dict[str, object]:
    planted = [r for r in records if r["type"] == "review" and not r["clean_case"]]
    clean = [r for r in records if r["clean_case"]]
    change = [r for r in records if r["type"] == "change"]
    review = planted + clean
    used = [r["usage"] for r in records if r["usage"]]
    mutated = [r["grade"]["mutants"] for r in change if "mutants" in r["grade"]]
    return {
        "caught": sum(len(m["caught"]) for m in mutated),
        "mutants": sum(m["total"] for m in mutated),
        "no_tests": sum(not m["test_files"] for m in mutated),
        "bad_suites": sum(bool(m["test_files"]) and not m["valid"] for m in mutated),
        "suites": len(mutated),
        "runs": len(records),
        "found": sum(r["grade"]["found"] for r in planted),
        "expected": sum(r["grade"]["expected"] for r in planted),
        "false_positives": sum(len(r["grade"]["false_positives"]) for r in clean),
        "false_positives_medium": sum(
            1 for r in clean for f in r["grade"]["false_positives"] if f["severity"] != "low"),
        "clean_runs": len(clean),
        "manual": sum(len(r["grade"]["manual"]) for r in review),
        "passed": sum(len(r["grade"]["passed"]) for r in change),
        "tests": sum(r["grade"]["total"] for r in change),
        "input": round(statistics.mean(u["input"] for u in used)) if used else None,
        "output": round(statistics.mean(u["output"] for u in used)) if used else None,
        "duration": round(statistics.mean(r["duration_s"] for r in records)) if records else None,
        "median_duration": round(statistics.median(r["duration_s"] for r in records)) if records else None,
        "failed": sum(r["status"] == "failed" for r in records),
        "timeouts": sum(r["status"] == "timeout" for r in records),
        "invalid": sum(r["status"] == "invalid" for r in records),
        "malformed": sum(bool(r["grade"].get("malformed")) for r in review),
        "modified": sum(bool(r["grade"].get("workspace_modified")) for r in review),
        "skill_loaded": sum(bool(r["skill_loaded"]) for r in records),
    }


def _table(header: Sequence[str], rows: Sequence[Sequence[object]]) -> str:
    lines = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    lines += ["| " + " | ".join("-" if cell is None else str(cell) for cell in row) + " |" for row in rows]
    return "\n".join(lines)


def _summary(records: Sequence[dict]) -> str:
    columns = [totals([r for r in records if r["condition"] == c]) for c in CONDITIONS]

    def row(label: str, value) -> List[object]:
        return [label, *(value(t) if t["runs"] else None for t in columns)]

    tests = [] if not any(t["suites"] for t in columns) else [
        row("Broken versions caught by the agent's tests", lambda t: share(t["caught"], t["mutants"])),
        row("Change runs without new tests", lambda t: share(t["no_tests"], t["suites"])),
        row("Change runs whose tests fail on correct code", lambda t: share(t["bad_suites"], t["suites"])),
    ]
    return _table(["Metric", *CONDITIONS], [
        row("Runs", lambda t: t["runs"]),
        row("Planted defects found", lambda t: share(t["found"], t["expected"])),
        row("Findings on clean cases (all)", lambda t: f"{t['false_positives']} in {t['clean_runs']} runs" if t["clean_runs"] else None),
        row("Findings on clean cases (medium or higher)", lambda t: f"{t['false_positives_medium']} in {t['clean_runs']} runs" if t["clean_runs"] else None),
        row("Findings for manual review", lambda t: t["manual"]),
        row("Hidden tests passed", lambda t: share(t["passed"], t["tests"])),
        row("Mean input tokens per run", lambda t: t["input"]),
        row("Mean output tokens per run", lambda t: t["output"]),
        row("Mean duration per run, s", lambda t: t["duration"]),
        row("Median duration per run, s", lambda t: t["median_duration"]),
        row("Failed / timed out / invalid", lambda t: f"{t['failed']} / {t['timeouts']} / {t['invalid']}"),
        row("Malformed review output", lambda t: t["malformed"]),
        row("Reviews that modified files", lambda t: t["modified"]),
        row("Skill observed loading", lambda t: share(t["skill_loaded"], t["runs"])),
        *tests,
    ])


def _paired(records: Sequence[dict]) -> List[Dict[str, dict]]:
    """Rounds in which both conditions of a case reported token usage."""
    pairs: Dict[tuple, Dict[str, dict]] = {}
    for r in records:
        if r["usage"] and r["condition"] in CONDITIONS:
            pairs.setdefault((r["case"], r["run"]), {})[r["condition"]] = r
    return [pair for pair in pairs.values() if len(pair) == len(CONDITIONS)]


def _change(pairs: Sequence[Dict[str, dict]], value: Callable[[dict], Optional[float]], digits: int = 0) -> Optional[str]:
    means = []
    for condition in CONDITIONS:
        values = [value(pair[condition]) for pair in pairs]
        if not values or any(v is None for v in values):
            return None
        means.append(statistics.mean(values))
    before, after = means
    difference = f" ({100 * (after - before) / before:+.0f}%)" if before else ""
    return f"{before:.{digits}f} -> {after:.{digits}f}{difference}"


def _overhead(records: Sequence[dict]) -> str:
    groups = (
        ("All", records),
        ("Review", [r for r in records if r["type"] == "review"]),
        ("Change", [r for r in records if r["type"] == "change"]),
        ("Holdout", [r for r in records if r["holdout"]]),
    )
    rows = []
    for label, group in groups:
        pairs = _paired(group)
        if pairs:
            rows.append([
                label, len(pairs),
                _change(pairs, lambda r: r["usage"]["input"]),
                _change(pairs, lambda r: r["usage"]["input"] - r["usage"]["cached_input"]),
                _change(pairs, lambda r: r["usage"]["output"]),
                _change(pairs, lambda r: r["duration_s"]),
                _change(pairs, lambda r: r["cost_usd"], 3),
            ])
    return _table(["Cases", "Pairs", "Input tokens", "Uncached input", "Output tokens", "Seconds", "Cost, USD"], rows)


def _three_conditions(records: Sequence[dict]) -> List[str]:
    """Change cases in all three conditions, and the verdict on tests."""
    change = [r for r in records if r["type"] == "change"]
    if not any(r["condition"] == TESTS_PROMPT for r in change):
        return []
    names = ("baseline", TESTS_PROMPT, "skill")
    columns = [totals([r for r in change if r["condition"] == c]) for c in names]

    def row(label: str, value) -> List[object]:
        return [label, *(value(t) if t["runs"] else None for t in columns)]

    rows, confirmed = criteria.tests_verdict(change)
    verdict = ("The skill's tests catch more broken versions than the one-line prompt: its effect on tests is confirmed."
               if confirmed else
               "The skill's tests do not catch more broken versions than the one-line prompt: "
               "its effect on tests is not confirmed.")
    return [
        "", "### Change cases, three conditions", "",
        _table(["Metric", *names], [
            row("Runs", lambda t: t["runs"]),
            row("Broken versions caught", lambda t: share(t["caught"], t["mutants"])),
            row("Runs without new tests", lambda t: share(t["no_tests"], t["suites"])),
            row("Runs whose tests fail on correct code", lambda t: share(t["bad_suites"], t["suites"])),
            row("Hidden tests passed", lambda t: share(t["passed"], t["tests"])),
            row("Mean input tokens per run", lambda t: t["input"]),
            row("Mean output tokens per run", lambda t: t["output"]),
            row("Median duration per run, s", lambda t: t["median_duration"]),
            row("Timed out", lambda t: t["timeouts"]),
        ]),
        "", "### Verdict on tests", "",
        _table(["Cases", "baseline", TESTS_PROMPT, "skill", "Skill against tests-prompt"], rows), "", verdict,
    ]


def _unfinished(records: Sequence[dict]) -> List[str]:
    return [f"- {r['case']} {r['condition']}-{r['run']}: {r['status']} after {round(r['duration_s'])} s"
            for r in records if r["status"] != "completed"]


def _case_rows(records: Sequence[dict]) -> List[List[object]]:
    rows = []
    for case in sorted({r["case"] for r in records}):
        for condition in (*CONDITIONS, TESTS_PROMPT):
            group = [r for r in records if r["case"] == case and r["condition"] == condition]
            if not group:
                continue
            t = totals(group)
            first = group[0]
            kind = "change" if first["type"] == "change" else ("clean" if first["clean_case"] else "planted")
            statuses = [r["status"] for r in group if r["status"] != "completed"]
            rows.append([
                case, kind, "yes" if first["holdout"] else "no", condition, len(group),
                share(t["found"], t["expected"]) if kind == "planted" else None,
                t["false_positives"] if kind == "clean" else None,
                t["manual"] if first["type"] == "review" else None,
                share(t["passed"], t["tests"]) if kind == "change" else None,
                share(t["caught"], t["mutants"]) if t["mutants"] else None,
                t["input"], t["output"], t["median_duration"], ", ".join(statuses) or "ok",
            ])
    return rows


def _manual_list(records: Sequence[dict]) -> List[str]:
    lines = []
    for r in records:
        grade = r["grade"]
        entries = [(f, f.get("reason")) for f in grade.get("manual", [])]
        entries += [(f, "finding on a clean case") for f in grade.get("false_positives", [])]
        for finding, reason in entries:
            explanation = " ".join(finding["explanation"].split()).replace("|", "\\|")[:200]
            lines.append(
                f"- {r['case']} {r['condition']}-{r['run']}: `{finding['file']}:{finding['line']}` "
                f"{finding['category']}, {finding['severity']} ({reason}): {explanation}"
            )
    return lines


def _mixed_pairs(records: Sequence[dict]) -> List[str]:
    """Pairs whose two conditions did not run under the same harness code."""
    versions: Dict[tuple, set] = {}
    for r in records:
        versions.setdefault((r["case"], r["run"]), set()).add(r["harness"])
    return sorted(f"{case} run {run}" for (case, run), seen in versions.items() if len(seen) > 1)


def render(results: Path) -> str:
    everything = compact.load(results)
    records = [r for r in everything if not r["superseded"]]
    if not records:
        raise ValueError(f"no recorded runs in {results}")
    parts = [f"# Benchmark results: {results.name}", "", NOTICE]
    for agent in sorted({r["agent"] for r in records}):
        mine = [r for r in records if r["agent"] == agent]
        replaced = [r for r in everything if r["agent"] == agent and r["superseded"]]
        superseded = len({r["superseded"] for r in replaced})
        failed = sum(r["status"] == "failed" for r in replaced)

        def values(key: str) -> str:
            return ", ".join(sorted({str(r[key]) for r in mine}))

        dates = sorted(r["started_at"][:10] for r in mine)
        parts += [
            "", f"## {agent}", "",
            f"Agent {values('agent_version')}; model {values('model')}; effort {values('effort')}; "
            f"skill commit {values('skill_commit')}; harness {values('harness')}; {dates[0]} to {dates[-1]}; {len(mine)} runs; "
            f"{superseded} superseded case folders holding {len(replaced)} runs, {failed} of them failed.",
        ]
        if _mixed_pairs(mine):
            parts += ["", f"Warning: conditions ran under different harness code: {', '.join(_mixed_pairs(mine))}."]
        if any("mutants" in r["grade"] for r in mine):
            rows, passed = criteria.evaluate(mine)
            parts += ["", "### Success criteria", "",
                      _table(["Criterion", "Cases", "baseline", "skill", "Result"], rows), "",
                      f"Benefit: {'yes' if passed else 'no'}."]
        parts += _three_conditions(mine)
        for label, holdout in (("Development cases", False), ("Holdout cases", True)):
            group = [r for r in mine if r["holdout"] is holdout and r["condition"] in CONDITIONS]
            if group:
                parts += ["", f"### {label}", "", _summary(group)]
        if _paired(mine):
            parts += [
                "", "### Overhead", "",
                "Mean per run, baseline -> skill, over rounds where both reported usage. "
                "Input includes cached tokens. Cost is what the agent reported, if it did.",
                "", _overhead(mine),
            ]
        parts += ["", "### Per case", "", _table(
            ["Case", "Type", "Holdout", "Condition", "Runs", "Found", "Clean findings", "Manual", "Hidden tests",
             "Broken caught", "Input tok", "Output tok", "Median s", "Status"], _case_rows(mine))]
        unfinished = _unfinished(mine)
        parts += ["", "### Timeouts and failed runs", "", *(unfinished or ["None."])]
        manual = _manual_list(mine)
        if manual:
            parts += ["", "### Findings to check by hand", "", *manual]
    return "\n".join(parts) + "\n"
