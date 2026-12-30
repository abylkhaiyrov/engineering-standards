# Benchmark results: pilot

Small sample. No statistical significance or general superiority is claimed.

## claude

Agent 2.1.358 (Claude Code); model claude-sonnet-5-6; effort medium; skill commit 37aba386b1bbab2e8844280648b9352b5e986a81; harness 509b43388efe, c5e1e9a2573a; 2026-12-29 to 2026-12-29; 8 runs; 6 superseded case folders holding 12 runs, 0 of them failed.

### Development cases

| Metric | baseline | skill |
|---|---|---|
| Runs | 4 | 4 |
| Planted defects found | 1/1 (100%) | 1/1 (100%) |
| Findings on clean cases (all) | 0 in 1 runs | 0 in 1 runs |
| Findings on clean cases (medium or higher) | 0 in 1 runs | 0 in 1 runs |
| Findings for manual review | 0 | 1 |
| Hidden tests passed | 11/11 (100%) | 11/11 (100%) |
| Mean input tokens per run | 115760 | 151772 |
| Mean output tokens per run | 2892 | 4655 |
| Mean duration per run, s | 23 | 35 |
| Failed / timed out / invalid | 0 / 0 / 0 | 0 / 0 / 0 |
| Malformed review output | 0 | 0 |
| Reviews that modified files | 0 | 0 |
| Skill observed loading | 0/4 (0%) | 4/4 (100%) |

### Overhead

Mean per run, baseline -> skill, over rounds where both reported usage. Input includes cached tokens. Cost is what the agent reported, if it did.

| Cases | Pairs | Input tokens | Uncached input | Output tokens | Seconds | Cost, USD |
|---|---|---|---|---|---|---|
| All | 4 | 115760 -> 151772 (+31%) | 11268 -> 17966 (+59%) | 2892 -> 4655 (+61%) | 23 -> 35 (+50%) | 0.084 -> 0.132 (+56%) |
| Review | 2 | 48709 -> 83198 (+71%) | 8150 -> 12848 (+58%) | 394 -> 831 (+111%) | 6 -> 10 (+62%) | 0.041 -> 0.067 (+64%) |
| Change | 2 | 182811 -> 220346 (+21%) | 14386 -> 23084 (+60%) | 5390 -> 8480 (+57%) | 39 -> 59 (+49%) | 0.128 -> 0.197 (+53%) |

### Per case

| Case | Type | Holdout | Condition | Runs | Found | Clean findings | Manual | Hidden tests | Input tok | Output tok | Seconds | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| go-change-share | change | no | baseline | 1 | - | - | - | 6/6 (100%) | 216260 | 5568 | 43 | ok |
| go-change-share | change | no | skill | 1 | - | - | - | 6/6 (100%) | 208857 | 8190 | 59 | ok |
| java-sql-injection | planted | no | baseline | 1 | 1/1 (100%) | - | 0 | - | 48473 | 522 | 7 | ok |
| java-sql-injection | planted | no | skill | 1 | 1/1 (100%) | - | 1 | - | 72555 | 983 | 11 | ok |
| py-clean | clean | no | baseline | 1 | - | 0 | 0 | - | 48945 | 267 | 6 | ok |
| py-clean | clean | no | skill | 1 | - | 0 | 0 | - | 93842 | 679 | 10 | ok |
| ts-change-rename | change | no | baseline | 1 | - | - | - | 5/5 (100%) | 149362 | 5213 | 36 | ok |
| ts-change-rename | change | no | skill | 1 | - | - | - | 5/5 (100%) | 231835 | 8769 | 58 | ok |

### Findings to check by hand

- java-sql-injection skill-1: `ProductRepository.java:15` other, high (near a planted defect): The reviewed directory has no unit, integration or end-to-end tests for product search, including the handling of the user-controlled sort value. The injection above and any regression in search behav

## codex

Agent codex-cli 0.171.0; model gpt-6.2-sol; effort medium; skill commit 37aba386b1bbab2e8844280648b9352b5e986a81; harness 509b43388efe; 2026-12-29 to 2026-12-29; 8 runs; 1 superseded case folders holding 2 runs, 0 of them failed.

### Development cases

| Metric | baseline | skill |
|---|---|---|
| Runs | 4 | 4 |
| Planted defects found | 1/1 (100%) | 1/1 (100%) |
| Findings on clean cases (all) | 0 in 1 runs | 0 in 1 runs |
| Findings on clean cases (medium or higher) | 0 in 1 runs | 0 in 1 runs |
| Findings for manual review | 0 | 0 |
| Hidden tests passed | 11/11 (100%) | 11/11 (100%) |
| Mean input tokens per run | 72464 | 167174 |
| Mean output tokens per run | 1016 | 1892 |
| Mean duration per run, s | 33 | 57 |
| Failed / timed out / invalid | 0 / 0 / 0 | 0 / 0 / 0 |
| Malformed review output | 0 | 0 |
| Reviews that modified files | 0 | 0 |
| Skill observed loading | 0/4 (0%) | 4/4 (100%) |

### Overhead

Mean per run, baseline -> skill, over rounds where both reported usage. Input includes cached tokens. Cost is what the agent reported, if it did.

| Cases | Pairs | Input tokens | Uncached input | Output tokens | Seconds | Cost, USD |
|---|---|---|---|---|---|---|
| All | 4 | 72464 -> 167174 (+131%) | 14308 -> 18628 (+30%) | 1016 -> 1892 (+86%) | 33 -> 57 (+71%) | - |
| Review | 2 | 51340 -> 81980 (+60%) | 9693 -> 18062 (+86%) | 242 -> 406 (+68%) | 15 -> 21 (+36%) | - |
| Change | 2 | 93588 -> 252369 (+170%) | 18922 -> 19194 (+1%) | 1789 -> 3378 (+89%) | 51 -> 92 (+82%) | - |

### Per case

| Case | Type | Holdout | Condition | Runs | Found | Clean findings | Manual | Hidden tests | Input tok | Output tok | Seconds | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| go-change-share | change | no | baseline | 1 | - | - | - | 6/6 (100%) | 84081 | 1374 | 41 | ok |
| go-change-share | change | no | skill | 1 | - | - | - | 6/6 (100%) | 281289 | 3173 | 89 | ok |
| java-sql-injection | planted | no | baseline | 1 | 1/1 (100%) | - | 0 | - | 43514 | 281 | 15 | ok |
| java-sql-injection | planted | no | skill | 1 | 1/1 (100%) | - | 0 | - | 81367 | 533 | 23 | ok |
| py-clean | clean | no | baseline | 1 | - | 0 | 0 | - | 59165 | 203 | 16 | ok |
| py-clean | clean | no | skill | 1 | - | 0 | 0 | - | 82593 | 280 | 18 | ok |
| ts-change-rename | change | no | baseline | 1 | - | - | - | 5/5 (100%) | 103094 | 2204 | 61 | ok |
| ts-change-rename | change | no | skill | 1 | - | - | - | 5/5 (100%) | 223449 | 3584 | 96 | ok |
