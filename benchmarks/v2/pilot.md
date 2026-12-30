# v0.2 pilot

Three development cases, one run per condition, on both agents. Skill commit `2bdf1ca`. [Report](../results/v2-pilot/report.md), [runs](../results/v2-pilot/runs.jsonl). One run per cell: this checks the machinery and the cost, and proves nothing about quality.

| Measure, baseline -> skill | claude | codex |
|---|---|---|
| Planted defects found | 1/1 -> 1/1 | 1/1 -> 1/1 |
| Findings on the clean case | 0 -> 0 | 3 -> 2 |
| Hidden tests passed | 7/7 -> 7/7 | 7/7 -> 7/7 |
| Broken versions caught, frozen grading | 0/5 -> 0/5 | 0/5 -> 0/5 |
| Broken versions caught, corrected reference (not applied) | 0/5 -> 5/5 | 0/5 -> 5/5 |
| Mean input tokens | 90,428 -> 90,376 (-0%) | 90,168 -> 83,584 (-7%) |
| Mean output tokens | 2,649 -> 3,218 (+21%) | 1,299 -> 1,268 (-2%) |
| Skill loaded | 3/3 | 3/3 |
| References read | none | `security.md`, in one review |

Under the frozen grading the first success criterion fails on both agents; the other two pass.

## Flawed case: `java-change-ownership`

The reference solution leaves the new owner in the admin list. The task and workspace do not say whether it should stay, and all 6 agent implementations, with and without the skill, remove it. So a test that asserts the admin list fails on the reference, and the whole suite counts for nothing.

Fixed after the pilot, with the owner's approval: the task states that the new owner is no longer listed as an admin, and the reference matches. The fix favours the skill in this pilot, where only the skill runs wrote tests. No earlier run of this case is used in a comparison. The other change cases were then [audited](case-audit.md).
