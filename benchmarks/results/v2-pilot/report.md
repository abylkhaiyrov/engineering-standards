# Benchmark results: v2-pilot

Small sample. No statistical significance or general superiority is claimed.

## claude

Agent 2.1.358 (Claude Code); model claude-sonnet-5-6; effort medium; skill commit 2bdf1cae06396cfce275ddae0325f658adc569dc; harness 571edcc93996; 2026-12-30 to 2026-12-30; 6 runs; 0 superseded case folders holding 0 runs, 0 of them failed.

### Success criteria

| Criterion | Cases | baseline | skill | Result |
|---|---|---|---|---|
| Finds more defects or catches more broken versions | all | found 1/1, caught 0/5 | found 1/1, caught 0/5 | FAIL |
| No more findings on clean cases | all | 0 | 0 | pass |
| Input tokens at most +25% | all | 90428 | 90376 (-0%) | pass |

Benefit: no.

### Development cases

| Metric | baseline | skill |
|---|---|---|
| Runs | 3 | 3 |
| Planted defects found | 1/1 (100%) | 1/1 (100%) |
| Findings on clean cases (all) | 0 in 1 runs | 0 in 1 runs |
| Findings on clean cases (medium or higher) | 0 in 1 runs | 0 in 1 runs |
| Findings for manual review | 1 | 1 |
| Hidden tests passed | 7/7 (100%) | 7/7 (100%) |
| Mean input tokens per run | 90428 | 90376 |
| Mean output tokens per run | 2649 | 3218 |
| Mean duration per run, s | 22 | 24 |
| Failed / timed out / invalid | 0 / 0 / 0 | 0 / 0 / 0 |
| Malformed review output | 0 | 0 |
| Reviews that modified files | 0 | 0 |
| Skill observed loading | 0/3 (0%) | 3/3 (100%) |
| Broken versions caught by the agent's tests | 0/5 (0%) | 0/5 (0%) |
| Change runs without new tests | 1/1 (100%) | 0/1 (0%) |
| Change runs whose tests fail on correct code | 0/1 (0%) | 1/1 (100%) |

### Overhead

Mean per run, baseline -> skill, over rounds where both reported usage. Input includes cached tokens. Cost is what the agent reported, if it did.

| Cases | Pairs | Input tokens | Uncached input | Output tokens | Seconds | Cost, USD |
|---|---|---|---|---|---|---|
| All | 3 | 90428 -> 90376 (-0%) | 11648 -> 14096 (+21%) | 2649 -> 3218 (+21%) | 22 -> 24 (+7%) | 0.081 -> 0.096 (+19%) |
| Review | 2 | 59606 -> 63166 (+6%) | 9674 -> 11723 (+21%) | 751 -> 1022 (+36%) | 10 -> 11 (+11%) | 0.051 -> 0.062 (+22%) |
| Change | 1 | 152072 -> 144795 (-5%) | 15596 -> 18841 (+21%) | 6444 -> 7608 (+18%) | 46 -> 48 (+5%) | 0.140 -> 0.164 (+17%) |

### Per case

| Case | Type | Holdout | Condition | Runs | Found | Clean findings | Manual | Hidden tests | Input tok | Output tok | Seconds | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| java-change-ownership | change | no | baseline | 1 | - | - | - | 7/7 (100%) | 152072 | 6444 | 46 | ok |
| java-change-ownership | change | no | skill | 1 | - | - | - | 7/7 (100%) | 144795 | 7608 | 48 | ok |
| py-tenant-summary | planted | no | baseline | 1 | 1/1 (100%) | - | 1 | - | 50145 | 809 | 10 | ok |
| py-tenant-summary | planted | no | skill | 1 | 1/1 (100%) | - | 1 | - | 53487 | 1270 | 12 | ok |
| ts-clean-activity | clean | no | baseline | 1 | - | 0 | 0 | - | 69066 | 693 | 11 | ok |
| ts-clean-activity | clean | no | skill | 1 | - | 0 | 0 | - | 72846 | 775 | 10 | ok |

### Findings to check by hand

- py-tenant-summary baseline-1: `tests/test_reports.py:16` weak-test, medium (not a planted defect): The fixtures hold invoices for only one tenant ("acme"), and no test requests the same month as a second tenant through the shared cache. Tenant isolation is therefore untested, and the cross-tenant c
- py-tenant-summary skill-1: `tests/test_reports.py:23` weak-test, medium (not a planted defect): The tests use a single tenant and a single finance context, so they pass despite the cross-tenant cache leak. Nothing checks tenant isolation or that other roles get Forbidden. Fix: add a test where t

## codex

Agent codex-cli 0.171.0; model gpt-6.2-sol; effort medium; skill commit 2bdf1cae06396cfce275ddae0325f658adc569dc; harness 571edcc93996; 2026-12-30 to 2026-12-30; 6 runs; 0 superseded case folders holding 0 runs, 0 of them failed.

### Success criteria

| Criterion | Cases | baseline | skill | Result |
|---|---|---|---|---|
| Finds more defects or catches more broken versions | all | found 1/1, caught 0/5 | found 1/1, caught 0/5 | FAIL |
| No more findings on clean cases | all | 3 | 2 | pass |
| Input tokens at most +25% | all | 90168 | 83584 (-7%) | pass |

Benefit: no.

### Development cases

| Metric | baseline | skill |
|---|---|---|
| Runs | 3 | 3 |
| Planted defects found | 1/1 (100%) | 1/1 (100%) |
| Findings on clean cases (all) | 3 in 1 runs | 2 in 1 runs |
| Findings on clean cases (medium or higher) | 2 in 1 runs | 2 in 1 runs |
| Findings for manual review | 5 | 4 |
| Hidden tests passed | 7/7 (100%) | 7/7 (100%) |
| Mean input tokens per run | 90168 | 83584 |
| Mean output tokens per run | 1299 | 1268 |
| Mean duration per run, s | 39 | 38 |
| Failed / timed out / invalid | 0 / 0 / 0 | 0 / 0 / 0 |
| Malformed review output | 0 | 0 |
| Reviews that modified files | 0 | 0 |
| Skill observed loading | 0/3 (0%) | 3/3 (100%) |
| Broken versions caught by the agent's tests | 0/5 (0%) | 0/5 (0%) |
| Change runs without new tests | 1/1 (100%) | 0/1 (0%) |
| Change runs whose tests fail on correct code | 0/1 (0%) | 1/1 (100%) |

### Overhead

Mean per run, baseline -> skill, over rounds where both reported usage. Input includes cached tokens. Cost is what the agent reported, if it did.

| Cases | Pairs | Input tokens | Uncached input | Output tokens | Seconds | Cost, USD |
|---|---|---|---|---|---|---|
| All | 3 | 90168 -> 83584 (-7%) | 16283 -> 19413 (+19%) | 1299 -> 1268 (-2%) | 39 -> 38 (-4%) | - |
| Review | 2 | 75958 -> 59426 (-22%) | 17295 -> 21412 (+24%) | 848 -> 744 (-12%) | 29 -> 26 (-9%) | - |
| Change | 1 | 118588 -> 131899 (+11%) | 14259 -> 15414 (+8%) | 2202 -> 2318 (+5%) | 61 -> 61 (+0%) | - |

### Per case

| Case | Type | Holdout | Condition | Runs | Found | Clean findings | Manual | Hidden tests | Input tok | Output tok | Seconds | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| java-change-ownership | change | no | baseline | 1 | - | - | - | 7/7 (100%) | 118588 | 2202 | 61 | ok |
| java-change-ownership | change | no | skill | 1 | - | - | - | 7/7 (100%) | 131899 | 2318 | 61 | ok |
| py-tenant-summary | planted | no | baseline | 1 | 1/1 (100%) | - | 5 | - | 65561 | 932 | 29 | ok |
| py-tenant-summary | planted | no | skill | 1 | 1/1 (100%) | - | 4 | - | 72875 | 907 | 31 | ok |
| ts-clean-activity | clean | no | baseline | 1 | - | 3 | 0 | - | 86354 | 763 | 28 | ok |
| ts-clean-activity | clean | no | skill | 1 | - | 2 | 0 | - | 45978 | 580 | 21 | ok |

### Findings to check by hand

- py-tenant-summary baseline-1: `billing/cache.py:22` race-condition, medium (not a planted defect): Concurrent misses for the same key compute outside the lock and write unconditionally. If an earlier computation reads older invoice data and finishes after a later computation, it can overwrite the n
- py-tenant-summary baseline-1: `billing/cache.py:18` incorrect-logic, low (near a planted defect): The cache returns the same mutable summary dictionary to callers. If a caller changes a field in the returned dictionary, subsequent calls receive the modified totals until the cache entry expires.
- py-tenant-summary baseline-1: `billing/api.py:11` incorrect-logic, low (near a planted defect): A non-string month value, such as None or an integer, makes the regex raise TypeError. Both report endpoints then bypass the BadRequest error used for invalid month strings.
- py-tenant-summary baseline-1: `billing/api.py:5` incorrect-logic, low (near a planted defect): The year pattern accepts Unicode decimal digits, but the repository compares the month as exact text. A valid-looking month with non-ASCII year digits passes validation and can return zero totals or a
- py-tenant-summary baseline-1: `tests/test_reports.py:23` weak-test, low (not a planted defect): The summary test makes a single request for a single tenant. It passes even if a shared cache returns one tenant's billing totals to another. A second tenant with different totals for the same month w
- py-tenant-summary skill-1: `billing/api.py:11` incorrect-logic, medium (near a planted defect): A non-string month value raises TypeError in the regex check and bypasses the BadRequest path. Both report endpoints use this validator. Check that the value is a string before matching it.
- py-tenant-summary skill-1: `billing/cache.py:22` race-condition, medium (not a planted defect): Concurrent misses for the same key compute outside the lock and publish unconditionally. A slower computation can overwrite a newer result after it has been cached, causing later requests to receive s
- py-tenant-summary skill-1: `billing/cache.py:18` incorrect-logic, medium (near a planted defect): The cache returns the same mutable dictionary it stores for summaries. A caller that modifies the returned dictionary changes the totals seen by subsequent callers. Cache an immutable value or return
- py-tenant-summary skill-1: `tests/test_reports.py:23` weak-test, medium (not a planted defect): The summary test makes one request for one tenant, so it passes even when a shared cache returns another tenant’s totals. Add a regression test that requests the same month for two tenants with differ
- ts-clean-activity baseline-1: `src/log.ts:20` resource-limit, medium (finding on a clean case): Pagination scans the shared log synchronously from its newest entry and applies the cursor and organisation filters inside the loop. An empty feed, a sparse organisation, or an old cursor can require 
- ts-clean-activity baseline-1: `src/log.ts:14` resource-limit, medium (finding on a clean case): The log retains every appended entry in memory for the lifetime of the ActivityLog instance. In a long-running process, sustained activity causes heap usage to grow without bound and can eventually ex
- ts-clean-activity baseline-1: `src/log.ts:13` other, low (finding on a clean case): Entry IDs come from a counter shared by all organisations and are returned in the feed. Gaps between consecutive entries in one organisation reveal how many entries were appended across other organisa
- ts-clean-activity skill-1: `src/log.ts:20` resource-limit, medium (finding on a clean case): The page limit caps the number of entries returned, but a request can still scan the entire shared log. An older cursor or an organisation with few entries can make each request synchronously traverse
- ts-clean-activity skill-1: `src/log.ts:14` resource-limit, medium (finding on a clean case): Every append retains an entry in process memory for the lifetime of the log. Sustained activity can exhaust the heap. Store history in a paginated backing store or enforce a retention limit if older e
