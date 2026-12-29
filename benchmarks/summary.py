#!/usr/bin/env python3
"""Rewrite the results block of the README from the raw records of a benchmark run."""
from __future__ import annotations

import sys
from pathlib import Path

BENCHMARKS = Path(__file__).resolve().parent
sys.path.insert(0, str(BENCHMARKS))

from bench import records, report  # noqa: E402

README = BENCHMARKS.parent / "README.md"
RESULTS = BENCHMARKS / "results/full"
START, END = "<!-- results:start -->", "<!-- results:end -->"
NAMES = {"claude": "Claude Code", "codex": "Codex"}


def _clean(totals: dict) -> str:
    return f"{totals['false_positives']} in {totals['clean_runs']} runs"


def block(results: Path) -> str:
    runs_kept = [r for r in records.load(results) if not r["superseded"]]
    agents = sorted({r["agent"] for r in runs_kept})
    header, described, columns = ["Measure"], [], []
    costs = (
        ("Input tokens", lambda r: r["usage"]["input"]),
        ("Uncached input tokens", lambda r: r["usage"]["input"] - r["usage"]["cached_input"]),
        ("Output tokens", lambda r: r["usage"]["output"]),
        ("Seconds", lambda r: r["duration_s"]),
    )
    cost_header, cost_columns, tests = ["Per run, baseline -> skill"], [], []
    for agent in agents:
        name = NAMES.get(agent, agent)
        mine = [r for r in runs_kept if r["agent"] == agent]
        first = mine[0]
        dates = sorted({r["started_at"][:10] for r in mine})
        described.append(
            f"{name} ({first['agent_version'].replace(' (Claude Code)', '')}, "
            f"`{first['model']}`, effort {first['effort']}), {' to '.join(sorted({dates[0], dates[-1]}))}")
        for condition in report.CONDITIONS:
            header.append(f"{name} {condition}")
            columns.append([r for r in mine if r["condition"] == condition])
        for kind in ("review", "change"):
            cost_header.append(f"{name} {kind}")
            cost_columns.append(report._paired([r for r in mine if r["type"] == kind]))
        written = []
        for condition in report.CONDITIONS:
            change = [r for r in mine if r["type"] == "change" and r["condition"] == condition]
            wrote = sum(r["test_lines_added"] > 0 for r in change)
            written.append(f"{wrote} of {len(change)}")
        tests.append(f"{name} {written[0]} -> {written[1]}")

    def quality(label, value, holdout=False):
        return [label, *(value(report.totals([r for r in group if r["holdout"] or not holdout])) for group in columns)]

    rows = [
        quality("Planted defects found", lambda t: report.share(t["found"], t["expected"])),
        quality("Hidden tests passed", lambda t: report.share(t["passed"], t["tests"])),
        quality("Hidden tests passed, holdout", lambda t: report.share(t["passed"], t["tests"]), True),
        quality("Findings on clean cases", _clean),
        quality("Findings on clean cases, holdout", _clean, True),
        quality("Other findings, not scored", lambda t: t["manual"]),
        quality("Runs that timed out", lambda t: t["timeouts"]),
    ]
    cost_rows = [[label, *(report._change(pairs, value) for pairs in cost_columns)] for label, value in costs]
    cases = len({r["case"] for r in runs_kept})
    runs = max(r["run"] for r in runs_kept)
    sample = f"Sample: {cases} cases, {runs} runs per case and condition."
    return "\n".join([
        f"{sample} {'; '.join(described)}.", "", report._table(header, rows), "",
        "Cost, mean per run. Input includes cached tokens.", "", report._table(cost_header, cost_rows), "",
        f"Change runs that added test code, baseline -> skill: {'; '.join(tests)}. This counts code, not its quality.",
    ])


def render(readme: str, results: Path) -> str:
    before, rest = readme.split(START)
    _, after = rest.split(END)
    return f"{before}{START}\n{block(results)}\n{END}{after}"


if __name__ == "__main__":
    README.write_text(render(README.read_text(encoding="utf-8"), RESULTS), encoding="utf-8")
