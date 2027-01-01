"""Success criteria for a skill version, fixed before the skill is edited."""
from __future__ import annotations

import statistics
from typing import List, Optional, Sequence, Tuple

MAX_INPUT_RATIO = 1.25
# A benefit must hold on every case and on the holdout cases alone.
SETS = ("all", "holdout")


def _quality(records: Sequence[dict]) -> dict:
    planted = [r for r in records if r["type"] == "review" and not r["clean_case"]]
    mutated = [r for r in records if "mutants" in r["grade"]]
    return {
        "found": sum(r["grade"]["found"] for r in planted),
        "expected": sum(r["grade"]["expected"] for r in planted),
        "caught": sum(len(r["grade"]["mutants"]["caught"]) for r in mutated),
        "mutants": sum(r["grade"]["mutants"]["total"] for r in mutated),
        "false_positives": sum(len(r["grade"]["false_positives"]) for r in records if r["clean_case"]),
    }


def _paired_input(records: Sequence[dict]) -> Tuple[Optional[float], Optional[float]]:
    pairs: dict = {}
    for r in records:
        if r["usage"]:
            pairs.setdefault((r["case"], r["run"]), {})[r["condition"]] = r["usage"]["input"]
    complete = [p for p in pairs.values() if "baseline" in p and "skill" in p]
    if not complete:
        return None, None
    return tuple(statistics.mean(p[c] for p in complete) for c in ("baseline", "skill"))


def evaluate(records: Sequence[dict]) -> Tuple[List[list], bool]:
    """Rows of (criterion, set, baseline, skill, result) for one agent, and whether all of them pass."""
    rows: List[list] = []
    for name in SETS:
        group = [r for r in records if name == "all" or r["holdout"]]
        if not group:
            continue
        base, skill = (_quality([r for r in group if r["condition"] == c]) for c in ("baseline", "skill"))
        before, after = _paired_input(group)

        def describe(q: dict) -> str:
            return f"found {q['found']}/{q['expected']}, caught {q['caught']}/{q['mutants']}"

        checks = (
            ("Finds more defects or catches more broken versions", describe(base), describe(skill),
             skill["found"] > base["found"] or skill["caught"] > base["caught"]),
            ("No more findings on clean cases", base["false_positives"], skill["false_positives"],
             skill["false_positives"] <= base["false_positives"]),
            (f"Input tokens at most +{round(100 * (MAX_INPUT_RATIO - 1))}%",
             None if before is None else round(before),
             None if after is None else f"{round(after)} ({100 * (after - before) / before:+.0f}%)",
             before is not None and after <= MAX_INPUT_RATIO * before),
        )
        rows += [[label, name, b, s, "pass" if passed else "FAIL"] for label, b, s, passed in checks]
    return rows, bool(rows) and all(row[-1] == "pass" for row in rows)


def tests_verdict(records: Sequence[dict]) -> Tuple[List[list], bool]:
    """Does the skill's gain on tests come from more than asking for tests?

    Confirmed only when, over all change cases, the skill's tests catch more broken versions than the tests
    written under the one-line prompt. Equal or fewer is not confirmed. The holdout row is shown beside it
    and does not change the verdict. Only rounds with both of those conditions count.
    """
    rounds: dict = {}
    for r in records:
        if "mutants" in r["grade"]:
            rounds.setdefault((r["case"], r["run"]), {})[r["condition"]] = r
    complete = [p for p in rounds.values() if "skill" in p and "tests-prompt" in p]
    rows: List[list] = []
    confirmed = False
    for name in SETS:
        group = [p for p in complete if name == "all" or p["skill"]["holdout"]]
        if not group:
            continue
        caught = {c: sum(len(p[c]["grade"]["mutants"]["caught"]) for p in group if c in p)
                  for c in ("baseline", "tests-prompt", "skill")}
        total = sum(p["skill"]["grade"]["mutants"]["total"] for p in group)
        difference = caught["skill"] - caught["tests-prompt"]
        rows.append([name, *(f"{caught[c]}/{total}" for c in ("baseline", "tests-prompt", "skill")),
                     "more" if difference > 0 else "equal" if difference == 0 else "fewer"])
        if name == "all":
            confirmed = difference > 0
    return rows, confirmed
