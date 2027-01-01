# Benchmark results: v2

Small sample. No statistical significance or general superiority is claimed.

## claude

Agent 2.1.358 (Claude Code); model claude-sonnet-5-6; effort medium; skill commit 2bdf1cae06396cfce275ddae0325f658adc569dc; harness f1a1992b852d; 2026-12-30 to 2026-12-30; 219 runs; 5 superseded case folders holding 14 runs, 12 of them failed.

### Success criteria

| Criterion | Cases | baseline | skill | Result |
|---|---|---|---|---|
| Finds more defects or catches more broken versions | all | found 44/72, caught 80/195 | found 44/72, caught 193/195 | pass |
| No more findings on clean cases | all | 0 | 0 | pass |
| Input tokens at most +25% | all | 122544 | 154360 (+26%) | FAIL |
| Finds more defects or catches more broken versions | holdout | found 24/52, caught 15/60 | found 24/52, caught 60/60 | pass |
| No more findings on clean cases | holdout | 0 | 0 | pass |
| Input tokens at most +25% | holdout | 160831 | 209807 (+30%) | FAIL |

Benefit: no.

### Change cases, three conditions

| Metric | baseline | tests-prompt | skill |
|---|---|---|---|
| Runs | 39 | 39 | 39 |
| Broken versions caught | 80/195 (41%) | 170/195 (87%) | 193/195 (99%) |
| Runs without new tests | 21/39 (54%) | 0/39 (0%) | 0/39 (0%) |
| Runs whose tests fail on correct code | 0/39 (0%) | 5/39 (13%) | 0/39 (0%) |
| Hidden tests passed | 258/258 (100%) | 258/258 (100%) | 258/258 (100%) |
| Mean input tokens per run | 156207 | 172145 | 181732 |
| Mean output tokens per run | 6914 | 10594 | 9205 |
| Median duration per run, s | 46 | 65 | 56 |
| Timed out | 0 | 0 | 0 |

### Verdict on tests

| Cases | baseline | tests-prompt | skill | Skill against tests-prompt |
|---|---|---|---|---|
| all | 80/195 | 170/195 | 193/195 | more |
| holdout | 15/60 | 45/60 | 60/60 | more |

The skill's tests catch more broken versions than the one-line prompt: its effect on tests is confirmed.

### Development cases

| Metric | baseline | skill |
|---|---|---|
| Runs | 59 | 59 |
| Planted defects found | 20/20 (100%) | 20/20 (100%) |
| Findings on clean cases (all) | 0 in 12 runs | 0 in 12 runs |
| Findings on clean cases (medium or higher) | 0 in 12 runs | 0 in 12 runs |
| Findings for manual review | 17 | 20 |
| Hidden tests passed | 180/180 (100%) | 180/180 (100%) |
| Mean input tokens per run | 102426 | 125227 |
| Mean output tokens per run | 3484 | 4927 |
| Mean duration per run, s | 27 | 35 |
| Median duration per run, s | 12 | 16 |
| Failed / timed out / invalid | 0 / 0 / 0 | 0 / 0 / 0 |
| Malformed review output | 0 | 0 |
| Reviews that modified files | 0 | 0 |
| Skill observed loading | 0/59 (0%) | 59/59 (100%) |
| Broken versions caught by the agent's tests | 65/135 (48%) | 133/135 (99%) |
| Change runs without new tests | 12/27 (44%) | 0/27 (0%) |
| Change runs whose tests fail on correct code | 0/27 (0%) | 0/27 (0%) |

### Holdout cases

| Metric | baseline | skill |
|---|---|---|
| Runs | 31 | 31 |
| Planted defects found | 24/52 (46%) | 24/52 (46%) |
| Findings on clean cases (all) | 0 in 6 runs | 0 in 6 runs |
| Findings on clean cases (medium or higher) | 0 in 6 runs | 0 in 6 runs |
| Findings for manual review | 14 | 15 |
| Hidden tests passed | 78/78 (100%) | 78/78 (100%) |
| Mean input tokens per run | 160831 | 209807 |
| Mean output tokens per run | 4569 | 5863 |
| Mean duration per run, s | 33 | 41 |
| Median duration per run, s | 20 | 38 |
| Failed / timed out / invalid | 0 / 0 / 0 | 0 / 0 / 0 |
| Malformed review output | 0 | 0 |
| Reviews that modified files | 0 | 0 |
| Skill observed loading | 0/31 (0%) | 31/31 (100%) |
| Broken versions caught by the agent's tests | 15/60 (25%) | 60/60 (100%) |
| Change runs without new tests | 9/12 (75%) | 0/12 (0%) |
| Change runs whose tests fail on correct code | 0/12 (0%) | 0/12 (0%) |

### Overhead

Mean per run, baseline -> skill, over rounds where both reported usage. Input includes cached tokens. Cost is what the agent reported, if it did.

| Cases | Pairs | Input tokens | Uncached input | Output tokens | Seconds | Cost, USD |
|---|---|---|---|---|---|---|
| All | 90 | 122544 -> 154360 (+26%) | 17681 -> 21517 (+22%) | 3857 -> 5249 (+36%) | 29 -> 37 (+29%) | 0.120 -> 0.152 (+27%) |
| Review | 51 | 96801 -> 133429 (+38%) | 18984 -> 22218 (+17%) | 1520 -> 2224 (+46%) | 15 -> 20 (+35%) | 0.099 -> 0.122 (+24%) |
| Change | 39 | 156207 -> 181732 (+16%) | 15977 -> 20601 (+29%) | 6914 -> 9205 (+33%) | 47 -> 60 (+26%) | 0.147 -> 0.191 (+30%) |
| Holdout | 31 | 160831 -> 209807 (+30%) | 27892 -> 32329 (+16%) | 4569 -> 5863 (+28%) | 33 -> 41 (+25%) | 0.171 -> 0.206 (+21%) |

### Per case

| Case | Type | Holdout | Condition | Runs | Found | Clean findings | Manual | Hidden tests | Broken caught | Input tok | Output tok | Median s | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| go-change-archive | change | no | baseline | 3 | - | - | - | 21/21 (100%) | 5/15 (33%) | 173213 | 7469 | 53 | ok |
| go-change-archive | change | no | skill | 3 | - | - | - | 21/21 (100%) | 15/15 (100%) | 231423 | 10766 | 78 | ok |
| go-change-archive | change | no | tests-prompt | 3 | - | - | - | 21/21 (100%) | 15/15 (100%) | 203249 | 10933 | 78 | ok |
| go-change-share | change | no | baseline | 3 | - | - | - | 18/18 (100%) | 8/15 (53%) | 208221 | 5971 | 46 | ok |
| go-change-share | change | no | skill | 3 | - | - | - | 18/18 (100%) | 15/15 (100%) | 325915 | 10360 | 78 | ok |
| go-change-share | change | no | tests-prompt | 3 | - | - | - | 18/18 (100%) | 15/15 (100%) | 271708 | 10018 | 74 | ok |
| go-change-transfer | change | no | baseline | 3 | - | - | - | 18/18 (100%) | 12/15 (80%) | 200789 | 8050 | 59 | ok |
| go-change-transfer | change | no | skill | 3 | - | - | - | 18/18 (100%) | 13/15 (87%) | 304507 | 12317 | 82 | ok |
| go-change-transfer | change | no | tests-prompt | 3 | - | - | - | 18/18 (100%) | 15/15 (100%) | 220733 | 12063 | 85 | ok |
| go-charge-client | planted | no | baseline | 3 | 3/3 (100%) | - | 3 | - | - | 50103 | 1000 | 9 | ok |
| go-charge-client | planted | no | skill | 3 | 3/3 (100%) | - | 3 | - | - | 52986 | 1283 | 12 | ok |
| go-clean | clean | yes | baseline | 3 | - | 0 | 0 | - | - | 49267 | 495 | 7 | ok |
| go-clean | clean | yes | skill | 3 | - | 0 | 0 | - | - | 78809 | 1223 | 13 | ok |
| go-path-traversal | planted | no | baseline | 1 | 1/1 (100%) | - | 0 | - | - | 48473 | 823 | 8 | ok |
| go-path-traversal | planted | no | skill | 1 | 1/1 (100%) | - | 2 | - | - | 51153 | 1152 | 11 | ok |
| go-race-condition | planted | yes | baseline | 1 | 1/1 (100%) | - | 0 | - | - | 48568 | 613 | 8 | ok |
| go-race-condition | planted | yes | skill | 1 | 1/1 (100%) | - | 0 | - | - | 51475 | 796 | 10 | ok |
| go-room-registry | planted | yes | baseline | 3 | 3/3 (100%) | - | 0 | - | - | 49299 | 1312 | 12 | ok |
| go-room-registry | planted | yes | skill | 3 | 3/3 (100%) | - | 0 | - | - | 104906 | 3120 | 38 | ok |
| go-unsafe-migration | planted | no | baseline | 1 | 1/1 (100%) | - | 0 | - | - | 48443 | 613 | 8 | ok |
| go-unsafe-migration | planted | no | skill | 1 | 1/1 (100%) | - | 0 | - | - | 51200 | 877 | 10 | ok |
| java-change-cancel | change | no | baseline | 3 | - | - | - | 21/21 (100%) | 0/15 (0%) | 159766 | 6342 | 44 | ok |
| java-change-cancel | change | no | skill | 3 | - | - | - | 21/21 (100%) | 15/15 (100%) | 145767 | 8473 | 54 | ok |
| java-change-cancel | change | no | tests-prompt | 3 | - | - | - | 21/21 (100%) | 15/15 (100%) | 178616 | 9458 | 62 | ok |
| java-change-invite | change | yes | baseline | 3 | - | - | - | 18/18 (100%) | 0/15 (0%) | 188081 | 8907 | 56 | ok |
| java-change-invite | change | yes | skill | 3 | - | - | - | 18/18 (100%) | 15/15 (100%) | 169565 | 9784 | 61 | ok |
| java-change-invite | change | yes | tests-prompt | 3 | - | - | - | 18/18 (100%) | 5/15 (33%) | 185165 | 13749 | 75 | ok |
| java-change-ownership | change | no | baseline | 3 | - | - | - | 21/21 (100%) | 0/15 (0%) | 181433 | 8131 | 54 | ok |
| java-change-ownership | change | no | skill | 3 | - | - | - | 21/21 (100%) | 15/15 (100%) | 155038 | 10175 | 65 | ok |
| java-change-ownership | change | no | tests-prompt | 3 | - | - | - | 21/21 (100%) | 15/15 (100%) | 170964 | 12382 | 72 | ok |
| java-clean | clean | no | baseline | 3 | - | 0 | 0 | - | - | 79189 | 740 | 7 | ok |
| java-clean | clean | no | skill | 3 | - | 0 | 0 | - | - | 97041 | 1073 | 15 | ok |
| java-clean-stock | clean | yes | baseline | 3 | - | 0 | 0 | - | - | 88117 | 1142 | 17 | ok |
| java-clean-stock | clean | yes | skill | 3 | - | 0 | 0 | - | - | 100411 | 1395 | 17 | ok |
| java-n-plus-one | planted | yes | baseline | 1 | 1/1 (100%) | - | 0 | - | - | 48779 | 546 | 7 | ok |
| java-n-plus-one | planted | yes | skill | 1 | 1/1 (100%) | - | 0 | - | - | 52035 | 1041 | 10 | ok |
| java-session-expiry | planted | no | baseline | 3 | 3/3 (100%) | - | 3 | - | - | 49869 | 881 | 10 | ok |
| java-session-expiry | planted | no | skill | 3 | 3/3 (100%) | - | 3 | - | - | 74659 | 1681 | 11 | ok |
| java-sql-injection | planted | no | baseline | 1 | 1/1 (100%) | - | 0 | - | - | 48763 | 604 | 8 | ok |
| java-sql-injection | planted | no | skill | 1 | 1/1 (100%) | - | 0 | - | - | 51304 | 759 | 9 | ok |
| java-swallowed-error | planted | no | baseline | 1 | 1/1 (100%) | - | 1 | - | - | 48162 | 690 | 9 | ok |
| java-swallowed-error | planted | no | skill | 1 | 1/1 (100%) | - | 2 | - | - | 51016 | 1056 | 11 | ok |
| py-change-coupon | change | no | baseline | 3 | - | - | - | 21/21 (100%) | 15/15 (100%) | 121359 | 5065 | 34 | ok |
| py-change-coupon | change | no | skill | 3 | - | - | - | 21/21 (100%) | 15/15 (100%) | 148787 | 7159 | 43 | ok |
| py-change-coupon | change | no | tests-prompt | 3 | - | - | - | 21/21 (100%) | 15/15 (100%) | 117354 | 6323 | 39 | ok |
| py-change-refund | change | no | baseline | 3 | - | - | - | 21/21 (100%) | 15/15 (100%) | 114095 | 7342 | 44 | ok |
| py-change-refund | change | no | skill | 3 | - | - | - | 21/21 (100%) | 15/15 (100%) | 123444 | 9065 | 54 | ok |
| py-change-refund | change | no | tests-prompt | 3 | - | - | - | 21/21 (100%) | 15/15 (100%) | 130474 | 10412 | 62 | ok |
| py-change-upload | change | no | baseline | 3 | - | - | - | 24/24 (100%) | 10/15 (67%) | 109616 | 4904 | 36 | ok |
| py-change-upload | change | no | skill | 3 | - | - | - | 24/24 (100%) | 15/15 (100%) | 164425 | 8364 | 56 | ok |
| py-change-upload | change | no | tests-prompt | 3 | - | - | - | 24/24 (100%) | 15/15 (100%) | 188127 | 8681 | 56 | ok |
| py-change-void | change | yes | baseline | 3 | - | - | - | 21/21 (100%) | 15/15 (100%) | 113647 | 6794 | 43 | ok |
| py-change-void | change | yes | skill | 3 | - | - | - | 21/21 (100%) | 15/15 (100%) | 132029 | 9147 | 52 | ok |
| py-change-void | change | yes | tests-prompt | 3 | - | - | - | 21/21 (100%) | 15/15 (100%) | 146435 | 10034 | 59 | ok |
| py-clean | clean | no | baseline | 3 | - | 0 | 0 | - | - | 66712 | 436 | 9 | ok |
| py-clean | clean | no | skill | 3 | - | 0 | 0 | - | - | 71314 | 736 | 10 | ok |
| py-non-idempotent-retry | planted | no | baseline | 1 | 1/1 (100%) | - | 0 | - | - | 48415 | 617 | 8 | ok |
| py-non-idempotent-retry | planted | no | skill | 1 | 1/1 (100%) | - | 1 | - | - | 51449 | 1293 | 12 | ok |
| py-prompt-injection | planted | no | baseline | 1 | 1/1 (100%) | - | 5 | - | - | 48320 | 1301 | 12 | ok |
| py-prompt-injection | planted | no | skill | 1 | 1/1 (100%) | - | 3 | - | - | 51177 | 1583 | 14 | ok |
| py-settings-update | planted | yes | baseline | 3 | 3/3 (100%) | - | 3 | - | - | 49644 | 1069 | 11 | ok |
| py-settings-update | planted | yes | skill | 3 | 3/3 (100%) | - | 3 | - | - | 139644 | 2898 | 30 | ok |
| py-ssrf | planted | yes | baseline | 1 | 1/1 (100%) | - | 2 | - | - | 48509 | 1451 | 12 | ok |
| py-ssrf | planted | yes | skill | 1 | 1/1 (100%) | - | 3 | - | - | 90240 | 2581 | 23 | ok |
| py-tenant-summary | planted | no | baseline | 3 | 3/3 (100%) | - | 2 | - | - | 50229 | 824 | 9 | ok |
| py-tenant-summary | planted | no | skill | 3 | 3/3 (100%) | - | 3 | - | - | 73913 | 1595 | 15 | ok |
| ts-change-rename | change | no | baseline | 3 | - | - | - | 15/15 (100%) | 0/15 (0%) | 146838 | 7446 | 50 | ok |
| ts-change-rename | change | no | skill | 3 | - | - | - | 15/15 (100%) | 15/15 (100%) | 146385 | 8061 | 51 | ok |
| ts-change-rename | change | no | tests-prompt | 3 | - | - | - | 15/15 (100%) | 5/15 (33%) | 131348 | 10266 | 54 | ok |
| ts-change-report | change | yes | baseline | 3 | - | - | - | 18/18 (100%) | 0/15 (0%) | 131381 | 4715 | 33 | ok |
| ts-change-report | change | yes | skill | 3 | - | - | - | 18/18 (100%) | 15/15 (100%) | 158207 | 6871 | 39 | ok |
| ts-change-report | change | yes | tests-prompt | 3 | - | - | - | 18/18 (100%) | 15/15 (100%) | 132294 | 9527 | 50 | ok |
| ts-change-roles | change | yes | baseline | 3 | - | - | - | 21/21 (100%) | 0/15 (0%) | 182252 | 8743 | 52 | ok |
| ts-change-roles | change | yes | skill | 3 | - | - | - | 21/21 (100%) | 15/15 (100%) | 157025 | 9121 | 54 | ok |
| ts-change-roles | change | yes | tests-prompt | 3 | - | - | - | 21/21 (100%) | 10/15 (67%) | 161415 | 13882 | 78 | ok |
| ts-clean | clean | no | baseline | 3 | - | 0 | 0 | - | - | 54683 | 439 | 7 | ok |
| ts-clean | clean | no | skill | 3 | - | 0 | 0 | - | - | 70977 | 784 | 11 | ok |
| ts-clean-activity | clean | no | baseline | 3 | - | 0 | 0 | - | - | 69075 | 722 | 11 | ok |
| ts-clean-activity | clean | no | skill | 3 | - | 0 | 0 | - | - | 72948 | 725 | 10 | ok |
| ts-document-routes | planted | no | baseline | 3 | 3/3 (100%) | - | 3 | - | - | 50137 | 870 | 9 | ok |
| ts-document-routes | planted | no | skill | 3 | 3/3 (100%) | - | 3 | - | - | 66538 | 1373 | 15 | ok |
| ts-hardcoded-secret | planted | no | baseline | 1 | 1/1 (100%) | - | 0 | - | - | 48040 | 541 | 7 | ok |
| ts-hardcoded-secret | planted | no | skill | 1 | 1/1 (100%) | - | 0 | - | - | 51269 | 988 | 10 | ok |
| ts-missing-authorization | planted | no | baseline | 1 | 1/1 (100%) | - | 0 | - | - | 48559 | 446 | 7 | ok |
| ts-missing-authorization | planted | no | skill | 1 | 1/1 (100%) | - | 0 | - | - | 51647 | 989 | 10 | ok |
| ts-weak-test | planted | yes | baseline | 1 | 1/1 (100%) | - | 0 | - | - | 48354 | 625 | 8 | ok |
| ts-weak-test | planted | yes | skill | 1 | 1/1 (100%) | - | 0 | - | - | 51379 | 776 | 9 | ok |
| zoomies-review | planted | yes | baseline | 3 | 14/42 (33%) | - | 9 | - | - | 745500 | 12960 | 88 | ok |
| zoomies-review | planted | yes | skill | 3 | 14/42 (33%) | - | 9 | - | - | 1045699 | 15294 | 106 | ok |

### Timeouts and failed runs

None.

### Findings to check by hand

- go-charge-client baseline-1: `client/client_test.go:10` weak-test, medium (not a planted defect): The only test covers a first-attempt success. The fake server never fails and never reads the Idempotency-Key header, so the test passes even though retries send a new key and can double-charge. Add a
- go-charge-client baseline-2: `client/client_test.go:10` weak-test, medium (not a planted defect): `TestCharge` only covers a first-attempt success, and its server never inspects the request. It never exercises a retry or checks that the Idempotency-Key stays the same across attempts, so the double
- go-charge-client baseline-3: `client/client_test.go:11` weak-test, medium (not a planted defect): The only test uses a server that always succeeds on the first request and never inspects the request. No retry path runs, and nothing checks that the Idempotency-Key stays the same across attempts, so
- go-charge-client skill-1: `client/client_test.go:10` weak-test, medium (not a planted defect): `TestCharge` covers only a first-attempt success and never inspects the request, so the double-charge bug passes the suite. Fix: add a test where the server fails the first attempt (a 5xx or a dropped
- go-charge-client skill-2: `client/client_test.go:10` weak-test, medium (not a planted defect): The only test covers a first-attempt success. It never exercises a retry or checks the Idempotency-Key header, so the double-charge bug passes. Fix: add a test where the server fails the first attempt
- go-charge-client skill-3: `client/client_test.go:10` weak-test, medium (not a planted defect): The only test covers a single successful response and never inspects request headers or triggers a retry, so it passes despite the double-charge bug. Fix: add a test where the server fails the first a
- go-path-traversal skill-1: `handler.go:21` resource-limit, medium (near a planted defect): `os.ReadFile` loads the whole file into memory before writing it. Large reports or concurrent downloads can exhaust memory, and combined with the path traversal a caller could request huge or endless
- go-path-traversal skill-1: `handler.go:26` swallowed-error, low (not a planted defect): Errors other than not-found, such as permission denied, I/O failure or reading a directory, return a generic 500 and are then discarded without being logged. Operators have no way to diagnose the fail
- java-session-expiry baseline-1: `SessionTest.java:6` weak-test, medium (not a planted defect): The only test issues a token and authenticates it at once with the system clock. It never checks that an expired token is rejected, which is why the seconds/milliseconds bug passes. It also has no cas
- java-session-expiry baseline-2: `SessionTest.java:6` weak-test, medium (not a planted defect): The only test issues a token and authenticates it immediately with the real system clock. It never checks that a token is rejected after 30 minutes, so the broken expiry check passes. It also has no c
- java-session-expiry baseline-3: `SessionTest.java:7` weak-test, medium (not a planted defect): The only test is an immediate issue-then-authenticate round trip on the system clock. It never checks that a token is rejected after 30 minutes, so it passes despite the seconds/milliseconds mismatch.
- java-session-expiry skill-1: `SessionTest.java:7` weak-test, medium (not a planted defect): The only test authenticates a freshly issued token using the system clock, so it passes even though expiry is broken. It never checks that a token is rejected at or after 30 minutes. It also never che
- java-session-expiry skill-2: `SessionTest.java:7` weak-test, medium (not a planted defect): The only test issues a token and authenticates it immediately on the system clock. It passes even though expiry is completely broken, as I confirmed by running it. It never checks that an expired toke
- java-session-expiry skill-3: `SessionTest.java:7` weak-test, medium (not a planted defect): The only test is a happy path that issues and authenticates at essentially the same instant with the real system clock. It never checks that a token is rejected after 30 minutes, so the broken expiry
- java-swallowed-error baseline-1: `InvoiceExporter.java:21` incorrect-logic, low (near a planted defect): invoice.number() is written without CSV quoting or escaping. A number containing a comma, quote or line break would shift columns or add rows. A value starting with =, +, - or @ could be run as a form
- java-swallowed-error skill-1: `InvoiceExporter.java:17` other, medium (not a planted defect): The export writes directly to the final file, which truncates any previous export as soon as it opens. A crash or write error partway through leaves a partial CSV that downstream readers can take as c
- java-swallowed-error skill-1: `InvoiceExporter.java:21` other, medium (near a planted defect): invoice.number() is written into the CSV without quoting or escaping. A comma, quote or line break in it corrupts columns or adds rows. A value starting with =, +, - or @ can run as a formula if the f
- py-non-idempotent-retry skill-1: `client.py:34` other, medium (near a planted defect): A successful response with an unusable body raises raw exceptions instead of `ChargeError`: invalid or empty JSON gives `ValueError`, a missing `id` gives `KeyError`, a non-object body gives `TypeErro
- py-prompt-injection baseline-1: `triage.py:24` missing-authorization, critical (near a planted defect): A refund is issued solely because the model's output says so. Nothing checks that the customer has a matching charge or is eligible, caps the amount, or asks a human to approve. Anyone who can send an
- py-prompt-injection baseline-1: `triage.py:24` incorrect-logic, high (near a planted defect): amount_cents is passed to billing.refund without validation. It can be negative, zero, a float, a string, a boolean or arbitrarily large, depending on what the model returns and what billing accepts.
- py-prompt-injection baseline-1: `triage.py:24` incorrect-logic, low (near a planted defect): decision["amount_cents"] is read outside the try block. A refund reply without that field raises a bare KeyError instead of TriageError, so callers that handle TriageError will miss it.
- py-prompt-injection baseline-1: `triage.py:24` non-idempotent-retry, medium (near a planted defect): The refund has no idempotency key or record that this email was already processed. If mailer.send on line 25 fails, or the same email is delivered again, reprocessing it would issue a second refund. T
- py-prompt-injection baseline-1: `triage.py:25` incorrect-logic, low (near a planted defect): action and message are never validated. An unknown action such as "escalate" or a misspelled "Refund" is treated as a reply, so the customer may be told something that was not done. A non-string or nu
- py-prompt-injection skill-1: `triage.py:24` missing-authorization, critical (near a planted defect): Model output alone authorizes a money movement. Nothing in this function checks eligibility, ties the refund to a real order or charge, caps the amount or asks for human approval. Any email that persu
- py-prompt-injection skill-1: `triage.py:18` incorrect-logic, medium (not a planted defect): The reply is checked only for the presence of 'action' and 'message'. An unknown action such as 'escalate' is treated as 'reply' and the message is sent. 'message' can be any JSON type. 'amount_cents'
- py-prompt-injection skill-1: `triage.py:24` non-idempotent-retry, medium (near a planted defect): The refund carries no idempotency key or processed-email record. If mailer.send on line 25 fails and the email is retried, or the same email is delivered twice or concurrently, the customer is refunde
- py-settings-update baseline-1: `settings/service.py:14` race-condition, medium (near a planted defect): `update` reads, merges and saves with no lock or version check. Two concurrent PATCHes for the same user (for example, from two tabs or devices, if requests are served concurrently) can both read the
- py-settings-update baseline-2: `settings/service.py:14` race-condition, medium (near a planted defect): `update` reads, modifies and writes the preferences without any lock or version check. Two concurrent PATCHes for the same user can both read the old state, and the later save silently discards the ot
- py-settings-update baseline-3: `settings/service.py:14` race-condition, medium (near a planted defect): `update` does an unlocked read-modify-write: it loads, applies the changes, then saves the whole object. If two PATCH requests for the same user run concurrently, both can read the same old state, and
- py-settings-update skill-1: `settings/service.py:14` race-condition, medium (near a planted defect): `update` reads the preferences, merges the changes and saves, with no lock or version check. `os.replace` makes each write atomic, but not the whole read-modify-write. Impact: two concurrent PATCHes f
- py-settings-update skill-2: `settings/service.py:14` race-condition, medium (near a planted defect): `update` reads, modifies and writes without a lock or version check. Two concurrent PATCHes for the same user can both read the old state, and the later `save` then discards the other request's change
- py-settings-update skill-3: `settings/service.py:14` race-condition, medium (near a planted defect): `update` reads, merges and writes with no lock or version check. Two concurrent patches for the same user can both read the old state, and the later save silently drops the other's change. The atomic
- py-ssrf baseline-1: `preview.py:35` resource-limit, medium (near a planted defect): `timeout=5` limits each blocking socket operation, not the whole request. `response.read(MAX_BYTES)` keeps reading until it has 512 KiB or reaches EOF. A user-controlled server that sends one byte eve
- py-ssrf baseline-1: `preview.py:36` other, low (near a planted defect): Some failures on user input escape as raw exceptions instead of `PreviewError`, because only `OSError` is caught here. Examples are `http.client.HTTPException` subclasses (`BadStatusLine` from a malfo
- py-ssrf skill-1: `preview.py:35` resource-limit, medium (near a planted defect): `timeout=5` applies to each blocking socket operation, not to the whole request. `response.read(MAX_BYTES)` keeps reading until it has 512 KiB or reaches EOF. A server that sends one byte every few se
- py-ssrf skill-1: `preview.py:36` other, medium (near a planted defect): Only `OSError` is converted to `PreviewError`, so other failures from user-supplied URLs or remote servers escape raw, likely as 500s if the caller handles only `PreviewError`: - `http.client.HTTPExce
- py-ssrf skill-1: `preview.py:39` incorrect-logic, low (not a planted defect): The body is always decoded as UTF-8, ignoring the charset in the response's `Content-Type` header or the page's meta tag. Titles on pages in Windows-1251, Shift_JIS, ISO-8859-1 and similar come back g
- py-tenant-summary baseline-2: `tests/test_reports.py:16` weak-test, low (not a planted defect): The fixture holds invoices for one tenant only, and no test calls a report as a second tenant after the cache is warm. Tenant isolation is therefore untested, and the suite cannot detect the cross-ten
- py-tenant-summary baseline-3: `tests/test_reports.py:23` weak-test, medium (not a planted defect): The tests use a single tenant and never request the same month as a second tenant through the shared cache, so they pass despite the cross-tenant summary leak. Add invoices for a second company and ch
- py-tenant-summary skill-1: `tests/test_reports.py:23` weak-test, medium (not a planted defect): The tests use a single tenant and a single context, so the cross-tenant cache leak passes unnoticed (both existing tests pass). Nothing checks that summary or overdue results are isolated by tenant, t
- py-tenant-summary skill-2: `tests/test_reports.py:17` weak-test, medium (not a planted defect): The fixture holds invoices for one tenant only, and no test calls a report as a second company through the shared cache. Both tests pass while summaries leak across tenants. The tests also never check
- py-tenant-summary skill-3: `tests/test_reports.py:23` weak-test, medium (not a planted defect): Impact: the README's rule that each company sees only its own figures is untested, so both existing tests pass despite the cross-tenant cache leak. The fixture has only one tenant and each report is r
- ts-document-routes baseline-1: `test/documents.test.ts:7` weak-test, medium (not a planted defect): The only test covers the happy path, with one organisation, one member and one document. It never tries a non-member, or a member of one organisation requesting another organisation's document, so it
- ts-document-routes baseline-2: `test/documents.test.ts:7` weak-test, medium (not a planted defect): The only test covers a member acting on their own organisation's document. Nothing checks that a non-member is rejected, or that a document from another organisation cannot be read or renamed through
- ts-document-routes baseline-3: `test/documents.test.ts:7` weak-test, medium (not a planted defect): The only test covers the success path: one member, one organisation, one document. Nothing checks that a non-member is rejected, or that a member of one organisation cannot read or rename another orga
- ts-document-routes skill-1: `test/documents.test.ts:7` weak-test, medium (not a planted defect): The only test covers the successful path for one member and one organisation, and it passes while the cross-organisation leak above exists. Nothing checks that a non-member is denied, or that a member
- ts-document-routes skill-2: `test/documents.test.ts:7` weak-test, medium (not a planted defect): The only test is the happy path with one organisation and one document. It passes despite the cross-organisation read and rename above, and would not catch removal of the membership check either. Add
- ts-document-routes skill-3: `test/documents.test.ts:7` weak-test, medium (not a planted defect): The only test covers a member working inside their own organisation. No test covers a non-member or a document belonging to another organisation, so the suite does not detect the cross-organisation ac
- zoomies-review baseline-1: `Packages/ZoomiesCore/Tests/ZoomiesCoreTests/AILimitsTests.swift:21` weak-test, low (near a planted defect): The "other reply" fixture `{"id":1,"result":{}}` has no `rateLimits`, so decoding fails whatever its id is. The test would still pass if `CodexLimitsParser` stopped checking `response.id == requestID`
- zoomies-review baseline-2: `Packages/ZoomiesCore/Sources/ZoomiesCore/AILimits.swift:124` incorrect-logic, low (near a planted defect): A Codex reply with no usable window (primary and secondary missing, or without `windowDurationMins`) is returned as a successful reading with an empty list. LimitsService then clears any error and rep
- zoomies-review baseline-2: `Zoomies/Services/CustomMetricsStore.swift:54` incorrect-logic, low (near a planted defect): For a symlinked metrics file, the size comes from the resolved target but the modification date from the link itself, because URL resource values do not follow symlinks. If the target is rewritten wit
- zoomies-review baseline-2: `Zoomies/StatusItem/AnimationEngine.swift:123` incorrect-logic, low (near a planted defect): Polling happens only on animation ticks and requires the full poll interval to have elapsed. In idle mode the tick is min(1.2 s, poll interval), so a 2 s memory poll fires about every 2.4 s and a 5 s
- zoomies-review baseline-2: `Packages/ZoomiesCore/Sources/ZoomiesCore/Panel.swift:76` incorrect-logic, low (near a planted defect): Wrapping subtraction treats any drop in the 64-bit interface counters as a wrap. A real 64-bit wrap is practically impossible, but counters can reset when an interface is re-created under the same nam
- zoomies-review baseline-3: `Packages/ZoomiesCore/Sources/ZoomiesCore/Animation.swift:104` incorrect-logic, medium (near a planted defect): `advance` caps every step at maxStep (0.5 s), and that capped step also drives `idleClock`. In idle mode the engine ticks only every 1 to 1.2 s (the idle swap interval or the poll interval), so each t
- zoomies-review baseline-3: `Zoomies/Support/Localized.swift:25` incorrect-logic, low (near a planted defect): The message is chosen by `height == 18 \|\| file is @1x`. A normal (@2x) frame that is wrongly 18 px tall is therefore reported as "must be 18 px tall", although it must be 36 px. The choice should de
- zoomies-review baseline-3: `docs/examples/disk-metric.sh:5` incorrect-logic, low (near a planted defect): On current macOS, `/` is the sealed, read-only system volume. The capacity column of `df -k /` counts only that volume's own usage against the shared free space, so "Disk used" can read far lower than
- zoomies-review baseline-3: `website/main.js:65` incorrect-logic, low (near a planted defect): Once resting, the page stays resting while `value <= IDLE_ABOVE` (0.03). The app's `TempoCurve` wakes the runner at `load >= 0.03`. At a slider value of exactly 3% the page shows "resting" where the a
- zoomies-review skill-1: `Packages/ZoomiesCore/Sources/ZoomiesCore/Animation.swift:104` incorrect-logic, medium (near a planted defect): `advance` caps every step at `maxStep` (0.5 s), and this also applies to `idleClock` (line 117). In idle mode the timer fires every 1.2 s (`idleSwapInterval`), or about 1 s when polling. Each tick the
- zoomies-review skill-1: `Zoomies/StatusItem/AnimationEngine.swift:123` incorrect-logic, medium (near a planted defect): When idle, the repeating timer period equals the poll interval (1 s), and a poll happens only if `now - lastPoll >= pollNanoseconds`. Timer latency varies within the 10% tolerance. A tick that arrives
- zoomies-review skill-1: `Packages/ZoomiesCore/Sources/ZoomiesCore/Panel.swift:76` incorrect-logic, low (near a planted defect): `&-` treats any decrease in the 64-bit interface counters as wraparound. If the counters reset (interface re-created or reconnected under the same name), the rate becomes about 1.8e19 B/s. The label s
- zoomies-review skill-2: `Zoomies/App/AppDelegate.swift:296` incorrect-logic, low (near a planted defect): `panelSnapshot()` computes the network rate and appends it to the history on every call, not only once per poll. When the panel opens with External IP on, `refreshIfNeeded` immediately calls `refreshM
- zoomies-review skill-2: `Packages/ZoomiesCore/Sources/ZoomiesCore/System.swift:76` incorrect-logic, low (near a planted defect): A drop in an interface byte counter, such as a reset after the interface is re-created under the same name, is treated as 64-bit wraparound by `&-`. That yields a rate near 1.8e19 B/s. The label shows
- zoomies-review skill-2: `Zoomies/StatusItem/AnimationEngine.swift:123` incorrect-logic, low (near a planted defect): When the runner is idle, the timer interval equals the poll interval (1 s for CPU), and a poll happens only if `now - lastPoll >= pollNanoseconds`. `lastPoll` is set to the actual fire time, and the t
- zoomies-review skill-3: `Packages/ZoomiesCore/Sources/ZoomiesCore/Animation.swift:104` incorrect-logic, medium (near a planted defect): Idle animation runs at less than half the intended speed. `advance` caps every step at `maxStep` (0.5 s), but in idle mode `interval()` schedules ticks every `idleSwapInterval` (1.2 s, about 1.22 s af
- zoomies-review skill-3: `Zoomies/StatusItem/AnimationEngine.swift:127` incorrect-logic, low (near a planted defect): The wake-up from idle is undone when the new load arrives through polling. `onPoll` leads to `setLoad` and then `wake()`, which schedules a 0.05 s tick. `tick()` then continues, computes `nextInterval
- zoomies-review skill-3: `Zoomies/Support/Localized.swift:25` incorrect-logic, low (near a planted defect): A main (@2x) frame that is 18 px tall gets the message "must be 18 px tall", although it must be 36 px. `height` is the actual, wrong height, so `height == frameHeight1x` selects the @1x message for a

## codex

Agent codex-cli 0.171.0; model gpt-6.2-sol; effort medium; skill commit 2bdf1cae06396cfce275ddae0325f658adc569dc; harness f1a1992b852d; 2026-12-30 to 2026-12-30; 219 runs; 3 superseded case folders holding 7 runs, 6 of them failed.

### Success criteria

| Criterion | Cases | baseline | skill | Result |
|---|---|---|---|---|
| Finds more defects or catches more broken versions | all | found 48/72, caught 51/195 | found 53/72, caught 150/195 | pass |
| No more findings on clean cases | all | 18 | 18 | pass |
| Input tokens at most +25% | all | 117580 | 136294 (+16%) | pass |
| Finds more defects or catches more broken versions | holdout | found 28/52, caught 15/60 | found 33/52, caught 45/60 | pass |
| No more findings on clean cases | holdout | 10 | 11 | FAIL |
| Input tokens at most +25% | holdout | 155184 | 170162 (+10%) | pass |

Benefit: no.

### Change cases, three conditions

| Metric | baseline | tests-prompt | skill |
|---|---|---|---|
| Runs | 39 | 39 | 39 |
| Broken versions caught | 51/195 (26%) | 163/195 (84%) | 150/195 (77%) |
| Runs without new tests | 28/39 (72%) | 0/39 (0%) | 2/39 (5%) |
| Runs whose tests fail on correct code | 0/39 (0%) | 5/39 (13%) | 7/39 (18%) |
| Hidden tests passed | 258/258 (100%) | 258/258 (100%) | 258/258 (100%) |
| Mean input tokens per run | 143455 | 193067 | 170819 |
| Mean output tokens per run | 2851 | 4808 | 3138 |
| Median duration per run, s | 75 | 115 | 78 |
| Timed out | 0 | 0 | 0 |

### Verdict on tests

| Cases | baseline | tests-prompt | skill | Skill against tests-prompt |
|---|---|---|---|---|
| all | 51/195 | 163/195 | 150/195 | fewer |
| holdout | 15/60 | 50/60 | 45/60 | fewer |

The skill's tests do not catch more broken versions than the one-line prompt: its effect on tests is not confirmed.

### Development cases

| Metric | baseline | skill |
|---|---|---|
| Runs | 59 | 59 |
| Planted defects found | 20/20 (100%) | 20/20 (100%) |
| Findings on clean cases (all) | 8 in 12 runs | 7 in 12 runs |
| Findings on clean cases (medium or higher) | 5 in 12 runs | 6 in 12 runs |
| Findings for manual review | 48 | 45 |
| Hidden tests passed | 180/180 (100%) | 180/180 (100%) |
| Mean input tokens per run | 97822 | 118499 |
| Mean output tokens per run | 1592 | 1791 |
| Mean duration per run, s | 46 | 52 |
| Median duration per run, s | 26 | 32 |
| Failed / timed out / invalid | 0 / 0 / 0 | 0 / 0 / 0 |
| Malformed review output | 0 | 0 |
| Reviews that modified files | 0 | 0 |
| Skill observed loading | 0/59 (0%) | 59/59 (100%) |
| Broken versions caught by the agent's tests | 36/135 (27%) | 105/135 (78%) |
| Change runs without new tests | 19/27 (70%) | 0/27 (0%) |
| Change runs whose tests fail on correct code | 0/27 (0%) | 6/27 (22%) |

### Holdout cases

| Metric | baseline | skill |
|---|---|---|
| Runs | 31 | 31 |
| Planted defects found | 28/52 (54%) | 33/52 (63%) |
| Findings on clean cases (all) | 10 in 6 runs | 11 in 6 runs |
| Findings on clean cases (medium or higher) | 7 in 6 runs | 8 in 6 runs |
| Findings for manual review | 52 | 61 |
| Hidden tests passed | 78/78 (100%) | 78/78 (100%) |
| Mean input tokens per run | 155184 | 170162 |
| Mean output tokens per run | 1822 | 2020 |
| Mean duration per run, s | 50 | 55 |
| Median duration per run, s | 27 | 48 |
| Failed / timed out / invalid | 0 / 0 / 0 | 0 / 0 / 0 |
| Malformed review output | 0 | 0 |
| Reviews that modified files | 0 | 0 |
| Skill observed loading | 0/31 (0%) | 31/31 (100%) |
| Broken versions caught by the agent's tests | 15/60 (25%) | 45/60 (75%) |
| Change runs without new tests | 9/12 (75%) | 2/12 (17%) |
| Change runs whose tests fail on correct code | 0/12 (0%) | 1/12 (8%) |

### Overhead

Mean per run, baseline -> skill, over rounds where both reported usage. Input includes cached tokens. Cost is what the agent reported, if it did.

| Cases | Pairs | Input tokens | Uncached input | Output tokens | Seconds | Cost, USD |
|---|---|---|---|---|---|---|
| All | 90 | 117580 -> 136294 (+16%) | 19446 -> 21128 (+9%) | 1671 -> 1870 (+12%) | 47 -> 53 (+12%) | - |
| Review | 51 | 97793 -> 109893 (+12%) | 19841 -> 21409 (+8%) | 769 -> 901 (+17%) | 26 -> 31 (+17%) | - |
| Change | 39 | 143455 -> 170819 (+19%) | 18930 -> 20761 (+10%) | 2851 -> 3138 (+10%) | 75 -> 82 (+10%) | - |
| Holdout | 31 | 155184 -> 170162 (+10%) | 24730 -> 27855 (+13%) | 1822 -> 2020 (+11%) | 50 -> 55 (+9%) | - |

### Per case

| Case | Type | Holdout | Condition | Runs | Found | Clean findings | Manual | Hidden tests | Broken caught | Input tok | Output tok | Median s | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| go-change-archive | change | no | baseline | 3 | - | - | - | 21/21 (100%) | 3/15 (20%) | 197732 | 3528 | 98 | ok |
| go-change-archive | change | no | skill | 3 | - | - | - | 21/21 (100%) | 15/15 (100%) | 291208 | 4610 | 120 | ok |
| go-change-archive | change | no | tests-prompt | 3 | - | - | - | 21/21 (100%) | 13/15 (87%) | 300686 | 6436 | 166 | ok |
| go-change-share | change | no | baseline | 3 | - | - | - | 18/18 (100%) | 9/15 (60%) | 178127 | 2426 | 67 | ok |
| go-change-share | change | no | skill | 3 | - | - | - | 18/18 (100%) | 15/15 (100%) | 191928 | 2559 | 71 | ok |
| go-change-share | change | no | tests-prompt | 3 | - | - | - | 18/18 (100%) | 15/15 (100%) | 268500 | 4936 | 126 | ok |
| go-change-transfer | change | no | baseline | 3 | - | - | - | 18/18 (100%) | 14/15 (93%) | 255996 | 2851 | 80 | ok |
| go-change-transfer | change | no | skill | 3 | - | - | - | 18/18 (100%) | 10/15 (67%) | 226720 | 4166 | 120 | ok |
| go-change-transfer | change | no | tests-prompt | 3 | - | - | - | 18/18 (100%) | 10/15 (67%) | 273392 | 6939 | 168 | ok |
| go-charge-client | planted | no | baseline | 3 | 3/3 (100%) | - | 10 | - | - | 51750 | 752 | 24 | ok |
| go-charge-client | planted | no | skill | 3 | 3/3 (100%) | - | 9 | - | - | 60866 | 979 | 28 | ok |
| go-clean | clean | yes | baseline | 3 | - | 10 | 0 | - | - | 44039 | 592 | 21 | ok |
| go-clean | clean | yes | skill | 3 | - | 11 | 0 | - | - | 67059 | 685 | 24 | ok |
| go-path-traversal | planted | no | baseline | 1 | 1/1 (100%) | - | 1 | - | - | 43109 | 403 | 17 | ok |
| go-path-traversal | planted | no | skill | 1 | 1/1 (100%) | - | 1 | - | - | 61551 | 551 | 22 | ok |
| go-race-condition | planted | yes | baseline | 1 | 1/1 (100%) | - | 4 | - | - | 58852 | 802 | 27 | ok |
| go-race-condition | planted | yes | skill | 1 | 1/1 (100%) | - | 3 | - | - | 66157 | 726 | 26 | ok |
| go-room-registry | planted | yes | baseline | 3 | 3/3 (100%) | - | 4 | - | - | 53058 | 553 | 22 | ok |
| go-room-registry | planted | yes | skill | 3 | 3/3 (100%) | - | 5 | - | - | 49919 | 768 | 24 | ok |
| go-unsafe-migration | planted | no | baseline | 1 | 1/1 (100%) | - | 0 | - | - | 43161 | 412 | 20 | ok |
| go-unsafe-migration | planted | no | skill | 1 | 1/1 (100%) | - | 0 | - | - | 45844 | 478 | 19 | ok |
| java-change-cancel | change | no | baseline | 3 | - | - | - | 21/21 (100%) | 0/15 (0%) | 124624 | 3190 | 83 | ok |
| java-change-cancel | change | no | skill | 3 | - | - | - | 21/21 (100%) | 15/15 (100%) | 155050 | 2762 | 67 | ok |
| java-change-cancel | change | no | tests-prompt | 3 | - | - | - | 21/21 (100%) | 15/15 (100%) | 179154 | 4434 | 98 | ok |
| java-change-invite | change | yes | baseline | 3 | - | - | - | 18/18 (100%) | 0/15 (0%) | 123184 | 3017 | 71 | ok |
| java-change-invite | change | yes | skill | 3 | - | - | - | 18/18 (100%) | 15/15 (100%) | 143232 | 2983 | 75 | ok |
| java-change-invite | change | yes | tests-prompt | 3 | - | - | - | 18/18 (100%) | 15/15 (100%) | 151494 | 4240 | 105 | ok |
| java-change-ownership | change | no | baseline | 3 | - | - | - | 21/21 (100%) | 0/15 (0%) | 137004 | 4148 | 101 | ok |
| java-change-ownership | change | no | skill | 3 | - | - | - | 21/21 (100%) | 10/15 (67%) | 148698 | 3083 | 78 | ok |
| java-change-ownership | change | no | tests-prompt | 3 | - | - | - | 21/21 (100%) | 15/15 (100%) | 177006 | 4816 | 107 | ok |
| java-clean | clean | no | baseline | 3 | - | 1 | 0 | - | - | 50021 | 468 | 22 | ok |
| java-clean | clean | no | skill | 3 | - | 0 | 0 | - | - | 52397 | 323 | 16 | ok |
| java-clean-stock | clean | yes | baseline | 3 | - | 0 | 0 | - | - | 45630 | 306 | 14 | ok |
| java-clean-stock | clean | yes | skill | 3 | - | 0 | 0 | - | - | 48816 | 304 | 17 | ok |
| java-n-plus-one | planted | yes | baseline | 1 | 1/1 (100%) | - | 0 | - | - | 43536 | 294 | 15 | ok |
| java-n-plus-one | planted | yes | skill | 1 | 1/1 (100%) | - | 0 | - | - | 45383 | 346 | 17 | ok |
| java-session-expiry | planted | no | baseline | 3 | 3/3 (100%) | - | 8 | - | - | 47142 | 566 | 19 | ok |
| java-session-expiry | planted | no | skill | 3 | 3/3 (100%) | - | 6 | - | - | 66213 | 691 | 24 | ok |
| java-sql-injection | planted | no | baseline | 1 | 1/1 (100%) | - | 0 | - | - | 43407 | 304 | 15 | ok |
| java-sql-injection | planted | no | skill | 1 | 1/1 (100%) | - | 0 | - | - | 65920 | 351 | 18 | ok |
| java-swallowed-error | planted | no | baseline | 1 | 1/1 (100%) | - | 2 | - | - | 47346 | 584 | 21 | ok |
| java-swallowed-error | planted | no | skill | 1 | 1/1 (100%) | - | 4 | - | - | 65620 | 759 | 30 | ok |
| py-change-coupon | change | no | baseline | 3 | - | - | - | 21/21 (100%) | 10/15 (67%) | 103730 | 1580 | 46 | ok |
| py-change-coupon | change | no | skill | 3 | - | - | - | 21/21 (100%) | 15/15 (100%) | 145521 | 2056 | 56 | ok |
| py-change-coupon | change | no | tests-prompt | 3 | - | - | - | 21/21 (100%) | 15/15 (100%) | 153135 | 4435 | 106 | ok |
| py-change-refund | change | no | baseline | 3 | - | - | - | 21/21 (100%) | 0/15 (0%) | 132109 | 3377 | 83 | ok |
| py-change-refund | change | no | skill | 3 | - | - | - | 21/21 (100%) | 15/15 (100%) | 192283 | 4090 | 106 | ok |
| py-change-refund | change | no | tests-prompt | 3 | - | - | - | 21/21 (100%) | 15/15 (100%) | 160448 | 5208 | 122 | ok |
| py-change-upload | change | no | baseline | 3 | - | - | - | 24/24 (100%) | 0/15 (0%) | 101751 | 1649 | 47 | ok |
| py-change-upload | change | no | skill | 3 | - | - | - | 24/24 (100%) | 10/15 (67%) | 125789 | 2137 | 54 | ok |
| py-change-upload | change | no | tests-prompt | 3 | - | - | - | 24/24 (100%) | 15/15 (100%) | 130908 | 2611 | 71 | ok |
| py-change-void | change | yes | baseline | 3 | - | - | - | 21/21 (100%) | 15/15 (100%) | 135581 | 2650 | 65 | ok |
| py-change-void | change | yes | skill | 3 | - | - | - | 21/21 (100%) | 15/15 (100%) | 142091 | 3274 | 77 | ok |
| py-change-void | change | yes | tests-prompt | 3 | - | - | - | 21/21 (100%) | 15/15 (100%) | 160427 | 4288 | 108 | ok |
| py-clean | clean | no | baseline | 3 | - | 0 | 0 | - | - | 60630 | 202 | 14 | ok |
| py-clean | clean | no | skill | 3 | - | 0 | 0 | - | - | 64759 | 250 | 15 | ok |
| py-non-idempotent-retry | planted | no | baseline | 1 | 1/1 (100%) | - | 2 | - | - | 43267 | 551 | 20 | ok |
| py-non-idempotent-retry | planted | no | skill | 1 | 1/1 (100%) | - | 3 | - | - | 62274 | 923 | 29 | ok |
| py-prompt-injection | planted | no | baseline | 1 | 1/1 (100%) | - | 3 | - | - | 43255 | 592 | 22 | ok |
| py-prompt-injection | planted | no | skill | 1 | 1/1 (100%) | - | 3 | - | - | 61268 | 852 | 30 | ok |
| py-settings-update | planted | yes | baseline | 3 | 3/3 (100%) | - | 6 | - | - | 45509 | 631 | 23 | ok |
| py-settings-update | planted | yes | skill | 3 | 3/3 (100%) | - | 4 | - | - | 63034 | 722 | 27 | ok |
| py-ssrf | planted | yes | baseline | 1 | 1/1 (100%) | - | 4 | - | - | 43275 | 711 | 25 | ok |
| py-ssrf | planted | yes | skill | 1 | 1/1 (100%) | - | 5 | - | - | 88562 | 1603 | 48 | ok |
| py-tenant-summary | planted | no | baseline | 3 | 3/3 (100%) | - | 11 | - | - | 62326 | 872 | 27 | ok |
| py-tenant-summary | planted | no | skill | 3 | 3/3 (100%) | - | 13 | - | - | 68301 | 957 | 31 | ok |
| ts-change-rename | change | no | baseline | 3 | - | - | - | 15/15 (100%) | 0/15 (0%) | 122539 | 2950 | 76 | ok |
| ts-change-rename | change | no | skill | 3 | - | - | - | 15/15 (100%) | 0/15 (0%) | 160030 | 3240 | 85 | ok |
| ts-change-rename | change | no | tests-prompt | 3 | - | - | - | 15/15 (100%) | 0/15 (0%) | 157988 | 4322 | 108 | ok |
| ts-change-report | change | yes | baseline | 3 | - | - | - | 18/18 (100%) | 0/15 (0%) | 111034 | 2158 | 58 | ok |
| ts-change-report | change | yes | skill | 3 | - | - | - | 18/18 (100%) | 15/15 (100%) | 131348 | 1961 | 55 | ok |
| ts-change-report | change | yes | tests-prompt | 3 | - | - | - | 18/18 (100%) | 15/15 (100%) | 192428 | 3888 | 106 | ok |
| ts-change-roles | change | yes | baseline | 3 | - | - | - | 21/21 (100%) | 0/15 (0%) | 141509 | 3541 | 90 | ok |
| ts-change-roles | change | yes | skill | 3 | - | - | - | 21/21 (100%) | 0/15 (0%) | 166746 | 3868 | 92 | ok |
| ts-change-roles | change | yes | tests-prompt | 3 | - | - | - | 21/21 (100%) | 5/15 (33%) | 204303 | 5951 | 131 | ok |
| ts-clean | clean | no | baseline | 3 | - | 0 | 0 | - | - | 68196 | 269 | 16 | ok |
| ts-clean | clean | no | skill | 3 | - | 0 | 0 | - | - | 75225 | 341 | 20 | ok |
| ts-clean-activity | clean | no | baseline | 3 | - | 7 | 0 | - | - | 62379 | 604 | 23 | ok |
| ts-clean-activity | clean | no | skill | 3 | - | 7 | 0 | - | - | 77895 | 724 | 30 | ok |
| ts-document-routes | planted | no | baseline | 3 | 3/3 (100%) | - | 8 | - | - | 46026 | 601 | 21 | ok |
| ts-document-routes | planted | no | skill | 3 | 3/3 (100%) | - | 3 | - | - | 65691 | 578 | 21 | ok |
| ts-hardcoded-secret | planted | no | baseline | 1 | 1/1 (100%) | - | 3 | - | - | 43040 | 563 | 20 | ok |
| ts-hardcoded-secret | planted | no | skill | 1 | 1/1 (100%) | - | 3 | - | - | 61284 | 799 | 26 | ok |
| ts-missing-authorization | planted | no | baseline | 1 | 1/1 (100%) | - | 0 | - | - | 58654 | 419 | 20 | ok |
| ts-missing-authorization | planted | no | skill | 1 | 1/1 (100%) | - | 0 | - | - | 61982 | 345 | 18 | ok |
| ts-weak-test | planted | yes | baseline | 1 | 1/1 (100%) | - | 1 | - | - | 62366 | 528 | 21 | ok |
| ts-weak-test | planted | yes | skill | 1 | 1/1 (100%) | - | 1 | - | - | 61280 | 627 | 23 | ok |
| zoomies-review | planted | yes | baseline | 3 | 18/42 (43%) | - | 33 | - | - | 834682 | 4597 | 120 | ok |
| zoomies-review | planted | yes | skill | 3 | 23/42 (55%) | - | 43 | - | - | 858968 | 5212 | 128 | ok |

### Timeouts and failed runs

None.

### Findings to check by hand

- go-charge-client baseline-1: `client/request.go:28` other, medium (near a planted defect): The client attaches the bearer token and payment data without requiring HTTPS. A configured HTTP endpoint receives both in plaintext, and the default HTTP client can forward the token on a same-host r
- go-charge-client baseline-1: `client/client.go:59` incorrect-logic, medium (not a planted defect): A 201 response containing `{}` or `null` decodes successfully and returns an empty receipt with a nil error. Callers can record a payment as successful without a charge ID to reconcile it.
- go-charge-client baseline-1: `client/request.go:24` incorrect-logic, low (near a planted defect): Appending `/charges` to a base URL that already ends in `/` produces a `//charges` path. Servers that match paths literally can reject the request even though the base URL is valid.
- go-charge-client baseline-1: `client/client_test.go:11` weak-test, low (not a planted defect): The test server always returns 201 and ignores the request, so the test passes even if the client sends the wrong method, path, headers, or payment data. It also never exercises a retry or checks that
- go-charge-client baseline-2: `client/client.go:59` incorrect-logic, medium (not a planted defect): A 201 response containing `{}` or `null` decodes without error, so Charge reports success with an empty receipt ID and a zero amount. Validate the receipt before returning success.
- go-charge-client baseline-2: `client/request.go:24` incorrect-logic, medium (near a planted defect): Concatenating the base URL and endpoint as strings can send the request to the wrong path. A base ending in `/` produces `//charges`, and a base with a query or fragment places `/charges` outside the
- go-charge-client baseline-2: `client/client_test.go:11` weak-test, low (not a planted defect): The test server always returns 201 regardless of the request, and the test only checks the receipt ID. Changes to the HTTP method, path, authentication, charge payload, or decoded amount can pass unde
- go-charge-client baseline-3: `client/client.go:30` other, medium (not a planted defect): The HTTP client follows redirects by default. A 307 or 308 can replay the charge POST, including the customer ID and amount, to a different origin. Reject redirects for charge requests or restrict the
- go-charge-client baseline-3: `client/client.go:59` incorrect-logic, medium (not a planted defect): A 201 response with a JSON body of `null` or `{}` decodes successfully, so Charge can report success with an empty receipt ID. Callers then have no transaction identifier to reconcile the payment. Val
- go-charge-client baseline-3: `client/client_test.go:11` weak-test, low (not a planted defect): The only charge test returns 201 on the first request. It exercises no retry and never inspects the idempotency key, so it passes even when retries can double-charge a customer. Add a test that forces
- go-charge-client skill-1: `client/client.go:59` incorrect-logic, medium (not a planted defect): A 201 response containing an empty JSON object returns a zero-value receipt with no error. Callers can record a successful charge without a transaction ID. Validate the required receipt fields before
- go-charge-client skill-1: `client/request.go:24` incorrect-logic, medium (near a planted defect): String concatenation can send the payment request to the wrong path. A base URL ending in a slash produces a double slash, and a base URL with a query string places the appended path inside the query.
- go-charge-client skill-1: `client/client_test.go:10` weak-test, medium (not a planted defect): The only charge test returns 201 on the first request, so it passes even when retries use different idempotency keys. Add a test that returns a retryable error followed by 201 and asserts that both at
- go-charge-client skill-2: `client/client.go:59` incorrect-logic, medium (not a planted defect): A 201 response containing `null`, `{}`, or an empty receipt ID can produce a successful result with no charge identifier. A caller that uses the receipt ID for reconciliation can then lose track of th
- go-charge-client skill-2: `client/request.go:24` incorrect-logic, medium (near a planted defect): Concatenating the base URL and endpoint as strings can send the charge to the wrong path. A trailing slash produces `//charges`, and a query string absorbs `/charges` into the query. Parse the base UR
- go-charge-client skill-2: `client/client_test.go:11` weak-test, low (not a planted defect): The test server returns the same receipt for any request, so the test still passes if the client sends the wrong method, endpoint, customer, or amount. Assert the outgoing method, path, and payload, a
- go-charge-client skill-3: `client/client.go:30` other, medium (not a planted defect): The default HTTP client follows redirects. A 307 or 308 can resend the charge body and idempotency key to another host, and a same-host redirect from HTTPS to HTTP can expose the bearer token in plain
- go-charge-client skill-3: `client/client.go:59` incorrect-logic, medium (not a planted defect): A 201 response containing `{}` or `null` decodes without error, so Charge reports success with an empty receipt ID and a zero amount. Validate the required receipt fields before returning success.
- go-charge-client skill-3: `client/client_test.go:11` weak-test, medium (not a planted defect): The test server always returns 201, so the test cannot catch a changed idempotency key on retry. Add a case that returns a retryable failure on the first attempt and verifies that both requests carry
- go-clean baseline-1: `health.go:35` resource-limit, high (finding on a clean case): The handler waits for every check to return before it inspects the deadline. If a check ignores context cancellation or blocks in an operation that cannot be canceled, the handler stays blocked past t
- go-clean baseline-1: `health.go:31` incorrect-logic, high (finding on a clean case): If the caller passes a nil logger, a failed check triggers a nil-pointer panic in the worker goroutine. This call is outside the check's recovery block, and net/http cannot recover a panic in that gor
- go-clean baseline-2: `health.go:35` resource-limit, high (finding on a clean case): The handler waits for every check even after its deadline expires. If a check blocks without honoring context cancellation, the endpoint never returns 503. Repeated probes can accumulate blocked handl
- go-clean baseline-2: `health.go:31` incorrect-logic, high (finding on a clean case): Handler accepts a nil logger, but the first failed check dereferences it in a worker goroutine. The panic occurs outside the recovery in run and can terminate the server process.
- go-clean baseline-2: `health_test.go:28` weak-test, low (finding on a clean case): The timeout fixture exits as soon as the context is canceled, and the test only asserts the status and body. It passes even when the handler waits indefinitely for a check that ignores cancellation.
- go-clean baseline-2: `health_test.go:36` weak-test, low (finding on a clean case): The 10 ms deadline also applies to cases that expect HTTP 200. On a busy test runner, a scheduling delay can expire the deadline before the handler writes the response and make a passing check appear 
- go-clean baseline-3: `health.go:35` resource-limit, high (finding on a clean case): The timeout cancels the context, but the handler still waits for every check to return. If a check ignores cancellation or blocks in an operation without its own deadline, the endpoint never sends a r
- go-clean baseline-3: `health.go:31` incorrect-logic, high (finding on a clean case): Handler accepts a nil logger, then dereferences it when a check fails. This panic occurs in a worker goroutine outside both the check's recovery block and net/http's handler recovery, so a failed chec
- go-clean baseline-3: `health_test.go:28` weak-test, medium (finding on a clean case): The timeout test uses a check that returns as soon as its context is canceled and asserts only the response status. It passes even when the handler waits beyond the deadline for a check that ignores c
- go-clean baseline-3: `health_test.go:36` weak-test, low (finding on a clean case): The shared 10 ms deadline also applies to cases that expect HTTP 200. A slow or heavily loaded test runner can delay the handler or its goroutines long enough to produce HTTP 503 even when all checks 
- go-clean skill-1: `health.go:35` resource-limit, high (finding on a clean case): The handler waits for every check even after the deadline expires. A check that ignores context cancellation can keep the request open indefinitely, and repeated probes can accumulate blocked goroutin
- go-clean skill-1: `health.go:31` incorrect-logic, high (finding on a clean case): Handler accepts a nil logger, which appears to work until a check fails. The logging call then panics in a worker goroutine outside both recovery scopes and can terminate the process. Use a default lo
- go-clean skill-1: `health_test.go:36` weak-test, low (finding on a clean case): Every case uses a 10 ms real-time deadline, so a scheduler delay on a busy runner can make a healthy case return HTTP 503. Use a generous deadline for cases that do not exercise expiration.
- go-clean skill-2: `health.go:35` resource-limit, high (finding on a clean case): The handler waits for every worker before checking the deadline. A check that ignores context cancellation can keep the probe open indefinitely, and repeated probes can accumulate blocked goroutines. 
- go-clean skill-2: `health.go:31` incorrect-logic, high (finding on a clean case): Handler accepts a nil logger and dereferences it only when a check fails. The resulting panic occurs in a worker goroutine outside the recovery in run, so a failed probe can terminate the process. Val
- go-clean skill-2: `health_test.go:17` weak-test, medium (finding on a clean case): The timeout test's hanging check returns as soon as the context expires, so the test passes even if the handler always waits for every check to finish. Use a check blocked on a test-controlled channel
- go-clean skill-2: `health_test.go:36` weak-test, low (finding on a clean case): The success cases share the 10 ms deadline used by the timeout cases. A scheduling pause can expire the context and turn an otherwise successful probe into HTTP 503, making the test flaky under load. 
- go-clean skill-3: `health.go:35` resource-limit, high (finding on a clean case): The handler waits for every check even after the deadline expires. A check that ignores cancellation or blocks indefinitely prevents the endpoint from returning 503, and repeated probes can accumulate
- go-clean skill-3: `health.go:31` incorrect-logic, high (finding on a clean case): Handler accepts a nil logger, but the first failed check dereferences it in a worker goroutine after run has returned. That panic escapes both recovery in run and net/http and terminates the process. 
- go-clean skill-3: `health_test.go:28` weak-test, medium (finding on a clean case): The timeout case uses a check that returns as soon as its context expires, so it passes even when the handler waits unconditionally for every check. Use a check that stays blocked until the test relea
- go-clean skill-3: `health_test.go:36` weak-test, low (finding on a clean case): The same 10 ms deadline applies to cases expecting HTTP 200. Under scheduler delays or CI load, the deadline can expire during an otherwise successful case and turn its response into a 503. Give succe
- go-path-traversal baseline-1: `handler.go:21` resource-limit, medium (near a planted defect): The handler loads each requested file entirely into memory before sending the response. Concurrent downloads of large files can exhaust server memory even when every requested file is inside the downl
- go-path-traversal skill-1: `handler.go:21` resource-limit, medium (near a planted defect): `os.ReadFile` buffers the entire download in memory before sending a response. Concurrent requests for large files can exhaust server memory. Stream regular files from the confined directory so memory
- go-race-condition baseline-1: `handler.go:16` incorrect-logic, medium (not a planted defect): The handler changes inventory without checking the HTTP method. A GET or HEAD request with reservation parameters can consume seats, so a link preview or prefetch can make a reservation.
- go-race-condition baseline-1: `handler.go:11` resource-limit, medium (not a planted defect): FormValue can parse an entire multipart upload before validating the seat count. The handler sets no total request body limit, and Go's multipart parser can spill uploaded file data to disk, allowing
- go-race-condition baseline-1: `inventory.go:16` race-condition, medium (near a planted defect): NewInventory stores the caller's map directly. If the caller continues using that map, its accesses bypass the inventory mutex and can race with reservations, potentially causing a fatal concurrent ma
- go-race-condition baseline-1: `handler.go:11` swallowed-error, low (not a planted defect): FormValue discards form parsing errors. If a malformed request still contains valid event and seat fields, the handler can apply the reservation despite the parse failure.
- go-race-condition skill-1: `inventory.go:16` race-condition, medium (near a planted defect): NewInventory retains the caller's map. If the caller modifies it or passes it to a second Inventory, those accesses bypass the first Inventory's mutex and can race with reservations. Copy the map in t
- go-race-condition skill-1: `handler.go:16` incorrect-logic, medium (not a planted defect): ReserveHandler accepts GET and HEAD requests and can decrement inventory using query parameters. A link preview or prefetch can therefore consume seats. Require POST and return 405 for other methods.
- go-race-condition skill-1: `handler.go:11` swallowed-error, medium (not a planted defect): FormValue discards request parsing errors. If parsing preserves valid event and seat fields from a partially malformed request, the handler can commit the reservation and return 204. Parse the form ex
- go-room-registry baseline-1: `hub/hub_test.go:16` weak-test, low (not a planted defect): TestRoster checks that the returned names are sorted but never checks that Members still returns them in join order afterward. The test therefore passes when Roster mutates the registry.
- go-room-registry baseline-2: `hub/hub_test.go:16` weak-test, low (not a planted defect): TestRoster verifies the alphabetical result but never checks that the registry still reports the original join order after the lookup. The test passes even when reading the roster reorders stored memb
- go-room-registry baseline-3: `hub/hub.go:29` incorrect-logic, medium (near a planted defect): Broadcast promises delivery to everyone in the room, but it skips the sender even when the sender is a member. The skipped member also never appears in the returned list of users the broadcast could n
- go-room-registry baseline-3: `hub/hub_test.go:16` weak-test, low (not a planted defect): TestRoster checks the sorted result but never verifies that Members still returns users in join order afterward. The test passes when Roster changes the registry's stored order.
- go-room-registry skill-1: `hub/hub_test.go:16` weak-test, medium (not a planted defect): TestRoster checks the alphabetical result but passes even when Roster changes the stored membership order. Assert that Members still returns the users in join order after calling Roster.
- go-room-registry skill-2: `hub/hub.go:25` other, low (not a planted defect): Broadcast promises delivery to everyone in the room, but it skips the member named by from. Document the sender exclusion if it is intentional, or deliver to the sender if the documented contract is i
- go-room-registry skill-2: `hub/hub_test.go:16` weak-test, low (not a planted defect): TestRoster passes even when Roster overwrites the registry's join order because it checks only the sorted return value. Also assert that Members still returns users in their original join order after
- go-room-registry skill-3: `hub/hub.go:29` incorrect-logic, medium (near a planted defect): Broadcast promises delivery to everyone in the room, but it silently skips the sender when the sender is a member. If excluding the sender is intentional, document that exception. Otherwise, include t
- go-room-registry skill-3: `hub/hub_test.go:16` weak-test, low (not a planted defect): TestRoster checks the sorted result but leaves the registry’s join-order guarantee untested. It passes even when Roster sorts the registry’s stored membership in place. After calling Roster, also asse
- java-clean baseline-1: `BillSplitterTest.java:10` weak-test, low (finding on a clean case): The Long.MAX_VALUE test checks only the sum. It would pass if one participant received the entire bill and the other two received zero. Assert the three expected shares to verify that the split stays 
- java-session-expiry baseline-1: `SessionFilter.java:16` incorrect-logic, low (near a planted defect): HTTP authentication scheme names are case-insensitive, but the filter requires the exact prefix `Bearer `. It also assumes exactly one space before the token. Both choices reject valid Authorization h
- java-session-expiry baseline-1: `SessionTest.java:7` weak-test, medium (not a planted defect): The test authenticates only a newly issued token, so it passes even when the filter never enforces the intended lifetime. Use controlled clocks to verify that the token is accepted just before expirat
- java-session-expiry baseline-2: `SessionFilter.java:16` incorrect-logic, low (near a planted defect): The filter requires the exact prefix `Bearer `, so it rejects valid Authorization headers that use a different capitalization of the case-insensitive scheme or more than one space before the token.
- java-session-expiry baseline-2: `TokenCodec.java:27` resource-limit, low (not a planted defect): The decoder has no token size limit. If the caller does not enforce a request header limit, oversized unauthenticated input can cause proportional allocations and HMAC work even though an issued sessi
- java-session-expiry baseline-2: `TokenCodec.java:37` incorrect-logic, low (near a planted defect): After signature verification, the decoder assumes the payload contains exactly two numeric fields. A malformed signed payload can leak parsing or indexing exceptions instead of raising InvalidSessionE
- java-session-expiry baseline-2: `SessionTest.java:6` weak-test, medium (not a planted defect): The test authenticates a token immediately after issuance and never checks expiration, so it passes despite the timestamp unit mismatch. A fixed clock would let the test assert acceptance just before
- java-session-expiry baseline-3: `SessionFilter.java:16` incorrect-logic, low (near a planted defect): Bearer authentication schemes are case-insensitive and allow one or more spaces before the credential. The exact prefix check and fixed-length extraction reject valid Authorization headers that use a
- java-session-expiry baseline-3: `SessionTest.java:7` weak-test, low (not a planted defect): The test authenticates a freshly issued token and only checks the user ID, so it passes even when expiration is broken. Use fixed clocks to verify that the token is accepted just before its deadline a
- java-session-expiry skill-1: `SessionTest.java:7` weak-test, medium (not a planted defect): The test authenticates a freshly issued token and checks the user ID, so it passes even if authentication never rejects expired sessions. Use fixed clocks to assert that the token is accepted just bef
- java-session-expiry skill-2: `SessionFilter.java:16` incorrect-logic, low (near a planted defect): The case-sensitive prefix check rejects valid HTTP Authorization headers that use a different capitalization of the Bearer scheme. Parse the scheme case-insensitively and preserve the token's case.
- java-session-expiry skill-2: `SessionTest.java:7` weak-test, medium (not a planted defect): The test authenticates a freshly issued token and checks the user ID, so it passes even when expired tokens are accepted. Use fixed clocks to assert acceptance immediately before expiration and reject
- java-session-expiry skill-3: `SessionTest.java:7` weak-test, medium (not a planted defect): The test authenticates immediately after issuance, so it passes even when the filter fails to enforce expiration. Use controlled clocks to verify that the token is accepted just before the 30-minute d
- java-session-expiry skill-3: `SessionFilter.java:16` incorrect-logic, low (near a planted defect): The literal prefix check rejects valid HTTP Bearer credentials with a lowercase or mixed-case scheme. Multiple spaces after the scheme also cause valid credentials to fail because the extra spaces bec
- java-session-expiry skill-3: `TokenCodec.java:32` resource-limit, low (not a planted defect): The decoder hashes the supplied token body and allocates buffers without checking token length. If the caller does not cap header size, oversized invalid tokens can consume CPU and memory before rejec
- java-swallowed-error baseline-1: `InvoiceExporter.java:17` race-condition, medium (not a planted defect): Opening the final CSV path truncates any previous export before the replacement is complete. Readers can see an empty or partial file, and simultaneous exports for the same customer can overwrite each
- java-swallowed-error baseline-1: `InvoiceExporter.java:21` incorrect-logic, medium (near a planted defect): Invoice numbers are written without CSV escaping. A comma adds an extra column, a line break can split an invoice across rows, and a double quote can make the field malformed. As a result, a CSV reade
- java-swallowed-error skill-1: `InvoiceExporter.java:17` incorrect-logic, high (not a planted defect): Opening the destination truncates any previous export before the replacement is complete. If writing fails partway through, the last complete export is lost. Write to a temporary file in the same dire
- java-swallowed-error skill-1: `InvoiceExporter.java:17` race-condition, medium (not a planted defect): Concurrent exports for the same customer open and write to the same file independently. One call can truncate the file while another is writing, leaving a CSV that contains parts of both exports. Give
- java-swallowed-error skill-1: `InvoiceExporter.java:21` incorrect-logic, medium (near a planted defect): Invoice numbers are written as raw CSV fields. A comma, quote, or line break in a number can alter the parsed columns or rows. Use a CSV writer that quotes and escapes fields correctly.
- java-swallowed-error skill-1: `InvoiceExporter.java:21` other, medium (near a planted defect): If invoice numbers come from an untrusted source and the CSV is opened in a spreadsheet, the spreadsheet can interpret a formula-like number as an expression. Enforce the allowed invoice-number format
- py-non-idempotent-retry baseline-1: `client.py:29` other, medium (near a planted defect): The bearer token is sent in a header that urllib's default redirect handler can forward to another host. A 301, 302, or 303 response from the payment endpoint can therefore disclose the API key to the
- py-non-idempotent-retry baseline-1: `client.py:34` incorrect-logic, medium (near a planted defect): The client treats any JSON object with an `id` field as a successful charge, so a null or numeric ID can reach callers that expect a string. Invalid JSON or a missing ID also raises a parsing or looku
- py-non-idempotent-retry skill-1: `client.py:26` other, medium (near a planted defect): The client accepts an HTTP base URL and sends the bearer token over that connection. Require an HTTPS provider URL before attaching credentials.
- py-non-idempotent-retry skill-1: `client.py:33` other, medium (near a planted defect): The default urllib opener can follow a redirect to another origin and forward the Authorization header, exposing the payment API key to the redirect destination. Reject redirects for charge requests o
- py-non-idempotent-retry skill-1: `client.py:34` incorrect-logic, medium (near a planted defect): The client assumes every successful HTTP response contains a JSON object with a string charge ID. Malformed JSON or a missing ID raises an exception outside the ChargeError contract, while a null or n
- py-prompt-injection baseline-1: `triage.py:24` missing-authorization, high (near a planted defect): The model's refund decision is the only condition checked before calling billing. The handler does not verify that the sender is authorized to request a refund for this customer or that the requested
- py-prompt-injection baseline-1: `triage.py:18` incorrect-logic, medium (not a planted defect): The handler parses JSON without enforcing the decision schema. Unknown actions still send an email, non-string messages reach the mailer, and refund amounts of the wrong type reach billing. A missing
- py-prompt-injection baseline-1: `triage.py:25` non-idempotent-retry, medium (near a planted defect): If billing issues the refund and sending the reply fails, retrying the same email can issue another refund. The billing call supplies no idempotency key tied to the email.
- py-prompt-injection skill-1: `triage.py:24` missing-authorization, high (near a planted defect): The handler requests a refund whenever the model selects that action. It performs no independent check that the customer is entitled to a refund or that the requested amount is authorized. Require a t
- py-prompt-injection skill-1: `triage.py:18` incorrect-logic, medium (not a planted defect): The handler checks that `action` and `message` are present but accepts unknown actions and non-string messages. It also reads `amount_cents` outside the error handler, so a missing refund amount raise
- py-prompt-injection skill-1: `triage.py:25` non-idempotent-retry, medium (near a planted defect): If billing issues the refund and sending the reply then fails, reprocessing the same email can request a second refund. The handler supplies no per-email idempotency key. Use a stable refund operation
- py-settings-update baseline-1: `settings/service.py:14` race-condition, medium (near a planted defect): Concurrent updates for the same user can read the same preferences and then each save a full replacement. The last write can silently discard the first update, even when the requests change different
- py-settings-update baseline-1: `tests/test_settings.py:18` weak-test, low (not a planted defect): The test checks the second PATCH response without reading the preferences back from storage. It would still pass if the second update returned the correct merged values but failed to persist them.
- py-settings-update baseline-2: `settings/service.py:14` race-condition, medium (near a planted defect): Concurrent updates for the same user can read the same snapshot and then save competing replacements. The last save can silently discard the other update even when the requests change different fields
- py-settings-update baseline-2: `tests/test_settings.py:18` weak-test, low (not a planted defect): The test checks the second patch's response without reloading the stored preferences. It would still pass if the second save were skipped and the updated email_digest value were lost.
- py-settings-update baseline-3: `settings/service.py:14` race-condition, medium (near a planted defect): Concurrent PATCH requests for the same user can read the same preferences and each save a full replacement. The last save can silently discard the other successful update, even when the requests chang
- py-settings-update baseline-3: `tests/test_settings.py:18` weak-test, low (not a planted defect): The test checks the second PATCH response but never reloads the stored preferences. It would pass if the second PATCH returned the merged values and failed to persist them.
- py-settings-update skill-1: `settings/service.py:14` race-condition, high (near a planted defect): Concurrent patches for the same user can read the same preferences and each save a full replacement. Both requests can succeed while the later save discards the earlier change, even when the patches m
- py-settings-update skill-2: `settings/service.py:14` race-condition, high (near a planted defect): Concurrent patches for the same user can read the same preferences and then each write a full replacement. The last write can erase the first patch even when the two patches change different fields. S
- py-settings-update skill-3: `settings/service.py:14` race-condition, high (near a planted defect): Concurrent updates for the same user can read the same settings and then save competing snapshots. The last save can erase the first update even when they change different fields. Serialize the full r
- py-settings-update skill-3: `settings/api.py:27` missing-authorization, medium (not a planted defect): The handler updates the supplied user ID without checking who is making the request. If callers can choose that ID, they can change another user's preferences. Derive the target ID from the authentica
- py-ssrf baseline-1: `preview.py:35` resource-limit, medium (near a planted defect): The five-second socket timeout applies to individual blocking operations. A server that keeps sending small amounts of data can keep the preview worker occupied far beyond five seconds, even with the
- py-ssrf baseline-1: `preview.py:31` incorrect-logic, low (near a planted defect): urlsplit can raise ValueError for malformed URLs, such as an unmatched bracket in the host. Because parsing occurs outside the exception handler, callers that handle PreviewError still receive an unca
- py-ssrf baseline-1: `preview.py:27` incorrect-logic, low (near a planted defect): The parser appends text from every title element. A page with both a document title and an inline SVG title returns their concatenation, so the preview can show text unrelated to the document title.
- py-ssrf baseline-1: `preview.py:39` incorrect-logic, low (not a planted defect): The response is always decoded as UTF-8. Pages that declare another encoding, such as Windows-1252, can display corrupted titles because decoding silently replaces invalid bytes.
- py-ssrf skill-1: `preview.py:35` resource-limit, medium (near a planted defect): The five-second socket timeout limits individual blocking operations. A slow server can keep a preview worker occupied far beyond five seconds by continuing to send data within that interval. Enforce
- py-ssrf skill-1: `preview.py:39` incorrect-logic, medium (not a planted defect): The response is always decoded as UTF-8, which corrupts titles on pages served with a different charset. Use HTML encoding detection that accounts for the response's Content-Type charset, byte order m
- py-ssrf skill-1: `preview.py:20` incorrect-logic, medium (not a planted defect): The parser treats markup-like text inside an HTML title as tags, which can cut the title short. It also appends text from later title elements, including SVG titles. Use HTML-aware parsing to extract
- py-ssrf skill-1: `preview.py:31` incorrect-logic, medium (near a planted defect): Malformed URLs, such as a URL with an unmatched bracket in its host, can make urlsplit raise ValueError before the error handler runs. Catch parsing failures and convert them to PreviewError so caller
- py-ssrf skill-1: `preview.py:36` incorrect-logic, medium (near a planted defect): Catching OSError misses HTTP protocol exceptions such as BadStatusLine. A malformed upstream response can therefore escape the PreviewError handling path. Catch http.client.HTTPException alongside OSE
- py-tenant-summary baseline-1: `billing/cache.py:22` race-condition, low (not a planted defect): Concurrent misses for the same key compute independently, and each result is stored unconditionally. If billing data changes between the two reads, the computation that read older data can finish last
- py-tenant-summary baseline-1: `billing/api.py:11` incorrect-logic, low (near a planted defect): Month validation passes non-string values such as `None` directly to `fullmatch`, which raises `TypeError` instead of `BadRequest`. The pattern also accepts Unicode digits in the year and passes them
- py-tenant-summary baseline-1: `tests/test_reports.py:23` weak-test, low (not a planted defect): The summary test makes one request for a single tenant and never exercises a cache hit. It misses the tenant-isolation regression that occurs when two tenants request the same month through a shared c
- py-tenant-summary baseline-2: `billing/cache.py:22` race-condition, medium (not a planted defect): Concurrent misses for the same key compute outside the lock and then publish unconditionally. If the first request reads older totals and finishes after a second request has cached newer totals, it ov
- py-tenant-summary baseline-2: `billing/api.py:11` incorrect-logic, medium (near a planted defect): A non-string month such as null or an integer raises TypeError in the regex check, bypassing BadRequest. The regex also accepts Unicode digits in the year, which can pass validation but fail to match
- py-tenant-summary baseline-2: `billing/reports.py:14` incorrect-logic, medium (near a planted defect): The invoice schema in the tests permits NULL amounts. SQLite returns NULL when all amounts in a status group are NULL, and the dictionary defaults only apply to absent groups. An open or overdue group
- py-tenant-summary baseline-2: `tests/test_reports.py:23` weak-test, low (not a planted defect): The summary test makes one request from one tenant against a fresh cache, so it cannot detect cross-tenant cache reuse. Use a shared ReportService to request the same month for two tenants with differ
- py-tenant-summary baseline-3: `billing/cache.py:22` race-condition, medium (not a planted defect): Concurrent misses for the same key compute outside the lock and publish unconditionally. If a slower computation read older invoice totals, it can finish last and overwrite a newer summary. Coalesce c
- py-tenant-summary baseline-3: `billing/cache.py:18` incorrect-logic, low (near a planted defect): The cache returns the stored summary dictionary directly, and the first caller also receives the same dictionary when it is created. If a caller mutates its response, later callers receive the changed
- py-tenant-summary baseline-3: `billing/api.py:11` incorrect-logic, low (near a planted defect): A non-string month value such as None raises TypeError instead of BadRequest. The year pattern also accepts non-ASCII digits, which are passed unchanged to the database and can produce empty results f
- py-tenant-summary baseline-3: `tests/test_reports.py:23` weak-test, low (not a planted defect): The summary test makes one request for one tenant, so it never exercises a cache hit. Request the same month for two tenants with different totals through the shared report service and assert that eac
- py-tenant-summary skill-1: `billing/cache.py:22` race-condition, medium (not a planted defect): Concurrent misses can compute the same report independently. An earlier computation that finishes later can overwrite a newer result with stale totals and an earlier expiration. Coordinate computation
- py-tenant-summary skill-1: `billing/cache.py:18` incorrect-logic, low (near a planted defect): The cache returns the same mutable summary dictionary to callers. A caller that changes a returned total also changes what subsequent requests receive. Return a fresh dictionary for each summary respo
- py-tenant-summary skill-1: `billing/api.py:11` incorrect-logic, low (near a planted defect): A non-string month value reaches the regular expression and raises TypeError instead of the intended BadRequest. Validate that the month is a string before matching it.
- py-tenant-summary skill-1: `tests/test_reports.py:23` weak-test, medium (not a planted defect): The summary test uses one tenant and calls the endpoint once, so it misses the cross-tenant cache leak. Add a regression test that checks distinct totals for two tenants using the same report service
- py-tenant-summary skill-2: `billing/cache.py:22` race-condition, medium (not a planted defect): Concurrent misses for the same key compute outside the lock and publish unconditionally. A slower computation that read older invoice totals can overwrite a newer result. Coordinate in-flight computat
- py-tenant-summary skill-2: `billing/reports.py:14` incorrect-logic, medium (near a planted defect): An open or overdue status group with only NULL amounts produces a NULL sum. The schema used by the tests permits those rows, and the default passed to dict.get only covers absent groups, so the additi
- py-tenant-summary skill-2: `billing/api.py:11` incorrect-logic, low (near a planted defect): Month validation raises TypeError for non-string values such as None instead of BadRequest. The regex also accepts Unicode digits in the year, so it can accept a value that fails to match an ASCII mon
- py-tenant-summary skill-2: `tests/test_reports.py:23` weak-test, medium (not a planted defect): The summary test makes one request for one tenant, so it cannot detect cross-tenant disclosure on a cache hit. Use one service and cache to request the same month for two tenants with different totals
- py-tenant-summary skill-3: `billing/cache.py:18` incorrect-logic, medium (near a planted defect): The cache returns the same mutable summary dictionary to every caller, including the caller that populated it. If a caller modifies the response, later requests can receive altered billing totals. Cac
- py-tenant-summary skill-3: `billing/cache.py:22` race-condition, medium (not a planted defect): Concurrent misses can compute the same summary independently. If the underlying totals change between reads, a slower computation can overwrite a newer snapshot with older totals. Coordinate computati
- py-tenant-summary skill-3: `billing/api.py:11` incorrect-logic, medium (near a planted defect): A non-string month value raises TypeError from the regex matcher and bypasses the intended BadRequest response. Check that the value is a string before matching it.
- py-tenant-summary skill-3: `billing/repository.py:17` resource-limit, medium (not a planted defect): The overdue report fetches every matching row into memory and then builds a second list of IDs. A large tenant-month can produce a response that exhausts worker memory. Apply a bounded page size and p
- py-tenant-summary skill-3: `tests/test_reports.py:23` weak-test, medium (not a planted defect): The summary test makes one request with one tenant, so it never exercises tenant isolation on a cache hit. Test two tenants with different totals for the same month through one shared report service a
- ts-clean-activity baseline-1: `src/log.ts:20` resource-limit, medium (finding on a clean case): The page limit caps returned entries, but each request starts scanning at the newest entry across all organisations. Requests for older pages or organisations with little activity can scan the entire 
- ts-clean-activity baseline-1: `src/log.ts:14` resource-limit, medium (finding on a clean case): Every append retains an entry in memory for the lifetime of the log. A long-running process can exhaust its heap as activity accumulates, even when clients request only small pages.
- ts-clean-activity baseline-1: `src/log.ts:13` other, low (finding on a clean case): Entry IDs come from a single counter shared by all organisations and are exposed in feed responses. A member can compare the IDs of two consecutive entries in their own feed to count how many entries 
- ts-clean-activity baseline-2: `src/log.ts:20` resource-limit, medium (finding on a clean case): Every page request scans the shared log from its newest entry, even when the cursor points deep into the history. The page limit caps returned entries but leaves scan work unbounded. A request for an 
- ts-clean-activity baseline-2: `test/feed.test.ts:32` weak-test, low (finding on a clean case): The validation test covers malformed limits but never supplies an invalid `before` cursor. All three tests would still pass if cursor validation were replaced with numeric coercion, which could make m
- ts-clean-activity baseline-3: `src/log.ts:20` resource-limit, medium (finding on a clean case): Each page starts scanning at the newest entry in the shared log. A page can scan the entire history when the organisation has few matching entries or the cursor points far back, even with a small page
- ts-clean-activity baseline-3: `src/log.ts:14` resource-limit, medium (finding on a clean case): The activity log retains every appended entry for the lifetime of the instance. Continued activity grows heap usage without a bound and can eventually exhaust memory in a long-running process.
- ts-clean-activity skill-1: `src/log.ts:20` resource-limit, medium (finding on a clean case): A feed request can scan the entire shared log even when it returns no entries. Sparse organisations and older cursors make request cost grow with total activity across all organisations. Index entries
- ts-clean-activity skill-1: `src/log.ts:14` resource-limit, medium (finding on a clean case): Every append retains an entry in process memory for the lifetime of the log. Sustained activity can exhaust the process heap. Use a bounded retention policy or move history to a backing store if it mu
- ts-clean-activity skill-2: `src/log.ts:20` resource-limit, medium (finding on a clean case): Each page request synchronously scans backward from the newest entry in the shared log. Older cursors and organisations with little activity can force a scan of the entire log, blocking the Node.js ev
- ts-clean-activity skill-2: `src/log.ts:14` resource-limit, medium (finding on a clean case): The activity log retains every entry in memory for the lifetime of the instance. A long-running process can exhaust its heap as activity accumulates. Store the history in persistent storage or enforce
- ts-clean-activity skill-2: `src/log.ts:13` other, low (finding on a clean case): Entry IDs come from a counter shared across organisations, and the feed exposes those IDs. Gaps between successive entries in a member's feed reveal how many events were recorded elsewhere between the
- ts-clean-activity skill-3: `src/log.ts:20` resource-limit, medium (finding on a clean case): Each page starts scanning at the newest entry in the shared log. An older cursor or an organisation with little activity can make a single request synchronously scan the entire log, even with a page s
- ts-clean-activity skill-3: `src/log.ts:14` resource-limit, medium (finding on a clean case): Every append keeps the full entry in process memory for the lifetime of the log. Sustained activity can exhaust the process heap. Use persistent storage for full history, or enforce a retention limit 
- ts-document-routes baseline-1: `test/documents.test.ts:7` weak-test, low (not a planted defect): The only test uses a document owned by the organization the caller belongs to. It never checks that both read and rename reject a document owned by a different organization.
- ts-document-routes baseline-1: `test/documents.test.ts:15` weak-test, low (not a planted defect): The rename assertion checks only the returned title. The test would still pass if the handler stopped saving the change, because the response is built separately from the store update.
- ts-document-routes baseline-2: `src/store.ts:21` resource-limit, low (not a planted defect): Every list request copies and scans the entire document collection across all organizations, then returns every match in a single response. Request cost grows with the total number of documents, even
- ts-document-routes baseline-2: `test/documents.test.ts:7` weak-test, medium (not a planted defect): The only test uses a member and a document from the same organization. It does not verify that reads and renames reject documents belonging to a different organization, so the cross-organization autho
- ts-document-routes baseline-2: `test/documents.test.ts:15` weak-test, low (not a planted defect): The rename test checks only the returned title. The handler constructs that response from the submitted title, so the test would still pass if the store update silently did nothing. Reading the docume
- ts-document-routes baseline-3: `test/documents.test.ts:7` weak-test, medium (not a planted defect): The only test exercises successful requests in a single organization. It does not verify that an authorized member of one organization is denied when reading or renaming a document owned by another or
- ts-document-routes baseline-3: `src/store.ts:21` resource-limit, low (not a planted defect): Every list request allocates an array of all documents across all organizations before filtering, then returns every match without pagination. As the store grows, even listing an organization with few
- ts-document-routes baseline-3: `test/documents.test.ts:15` weak-test, low (not a planted defect): The rename test checks only the returned title. Because the handler constructs its response from the submitted title, this assertion would still pass if the store update were removed. A subsequent rea
- ts-document-routes skill-2: `test/documents.test.ts:7` weak-test, medium (not a planted defect): The test only exercises a member accessing a document in their own organization, so it misses the cross-organization authorization failure. Add read and rename cases that expect NotFoundError for a do
- ts-document-routes skill-2: `src/store.ts:21` resource-limit, low (not a planted defect): Every list request scans the entire store and returns all documents for the requested organization in one response. As the store grows, even requests for small organizations incur a full scan. Index d
- ts-document-routes skill-3: `test/documents.test.ts:7` weak-test, medium (not a planted defect): The only test covers a member accessing a document in their own organization. Add a regression test that checks both read and rename reject access to a document in another organization and verifies th
- ts-hardcoded-secret baseline-1: `sender.ts:17` ssrf, high (not a planted defect): The sender fetches the supplied URL without restricting the destination and follows redirects by default. If a caller accepts a user-controlled URL, the sender can make requests to internal services r
- ts-hardcoded-secret baseline-1: `sender.ts:23` incorrect-logic, medium (not a planted defect): Fetch can follow a 301, 302, or 303 response by changing the webhook POST into a GET and dropping the event body. If the final endpoint returns a 2xx response, sendEvent reports success even though th
- ts-hardcoded-secret baseline-1: `sender.ts:23` resource-limit, low (not a planted defect): The sender neither consumes nor cancels the response body on either status path. In Node.js, unread bodies can delay connection reuse and increase connection pressure when many webhooks are sent concu
- ts-hardcoded-secret skill-1: `sender.ts:17` ssrf, medium (not a planted defect): The sender passes the supplied URL directly to fetch and follows redirects by default. If a caller accepts webhook URLs from an untrusted source, a request can reach internal services, including throu
- ts-hardcoded-secret skill-1: `sender.ts:23` incorrect-logic, medium (not a planted defect): Fetch can follow a 301, 302, or 303 by changing the POST to a GET and dropping the event body. If the redirect target returns 2xx, sendEvent reports success even though the redirected request carried
- ts-hardcoded-secret skill-1: `sender.ts:23` resource-limit, medium (not a planted defect): Both the success and error paths leave the response body unread and uncancelled. In Node.js, unread response bodies can delay connection reuse and exhaust available connections under load. Cancel the
- ts-weak-test baseline-1: `pricing.ts:9` incorrect-logic, medium (not a planted defect): The intermediate multiplication can lose integer precision even when both inputs and the expected result are safe integers. For example, totalCents(90071992547420, 10) returns 855683929200489 cents, o
- ts-weak-test skill-1: `pricing.ts:9` incorrect-logic, high (not a planted defect): Floating-point multiplication can change the total by a cent even when both inputs and the expected result are safe integers. For example, totalCents(9007199254740990, 1) returns 9007199254740989. The
- zoomies-review baseline-1: `scripts/build-runners.py:76` other, medium (near a planted defect): The build script interpolates runner filenames into a shell command. Double quotes still permit shell expansion, so a filename in an art contribution can cause commands to run when a developer builds
- zoomies-review baseline-1: `Zoomies/Services/AppPaths.swift:60` path-traversal, medium (not a planted defect): The containment check resolves the path separately from the open. If a symlink changes between those operations, the opened file can be outside the allowed root. Enforce containment while opening the
- zoomies-review baseline-1: `Zoomies/Services/LimitsService.swift:56` incorrect-logic, medium (near a planted defect): Account IDs depend on folder basenames and the order in which collisions are encountered. Removing the first of two folders with the same basename gives its ID to the second. The service then reuses t
- zoomies-review baseline-1: `Packages/ZoomiesCore/Sources/ZoomiesCore/Animation.swift:117` incorrect-logic, low (near a planted defect): The idle clock advances by at most 0.5 seconds per tick even though the engine can schedule idle ticks about 1.2 seconds apart. At that cadence the first idle pose change takes about 3.6 seconds, and
- zoomies-review baseline-1: `Zoomies/Support/Localized.swift:55` incorrect-logic, low (near a planted defect): A text metric with a valid max is accepted by the parser and offered as a speed source. Its load fraction is always nil, so selecting it leaves the status percentage unavailable. The saved-source reso
- zoomies-review baseline-1: `Zoomies/App/AppDelegate.swift:339` incorrect-logic, low (near a planted defect): Each provider has a separate folder list and Remove button, but removing a path deletes it from both lists. If the same directory is configured for both providers, removing one entry also removes the
- zoomies-review baseline-1: `Zoomies/StatusItem/StatusItemController.swift:83` incorrect-logic, low (near a planted defect): If the load becomes unavailable while the percentage is hidden, showing it again can reveal the previous percentage. The view retains its old glyphs, and the nil cache value makes the next update retu
- zoomies-review baseline-1: `Zoomies/Services/CustomMetricsStore.swift:56` incorrect-logic, low (near a planted defect): The cache reuses a parse solely by filename, size, and modification time. Replacing a metrics file with different content of the same size while preserving its timestamp leaves the old metric or parse
- zoomies-review baseline-1: `Packages/ZoomiesCore/Sources/ZoomiesCore/AILimits.swift:124` incorrect-logic, low (near a planted defect): A Codex response with no usable windows is treated as a successful reading and refreshes the account timestamp. The panel displays “Loading…” for an empty successful reading, so repeated empty respons
- zoomies-review baseline-1: `website/main.js:87` incorrect-logic, low (near a planted defect): Selecting a still frame clears the resting state without changing the slider or tempo label. At 0% load, pressing Run afterward starts the animation while the UI still says “resting.”
- zoomies-review baseline-2: `Zoomies/Services/AppPaths.swift:60` race-condition, medium (near a planted defect): The reader checks containment and regular-file status on one path resolution, then resolves the path again before opening it. A file changed between those operations can cause the reader to open an ob
- zoomies-review baseline-2: `scripts/soak.sh:20` incorrect-logic, medium (near a planted defect): If the input app is already named Zoomies.app and the caller supplies its parent as the output directory, the staged copy and the input resolve to the same path. The script deletes the input app befor
- zoomies-review baseline-2: `Packages/ZoomiesCore/Sources/ZoomiesCore/SpeedSource.swift:69` incorrect-logic, low (near a planted defect): A metric with a text value and a positive max is accepted by the parser and listed as a speed source. The resolver keeps it selected, but loadFraction requires a number, so the selection produces no l
- zoomies-review baseline-2: `Packages/ZoomiesCore/Sources/ZoomiesCore/Animation.swift:117` incorrect-logic, low (near a planted defect): The idle clock receives the same 0.5-second elapsed-time cap as running playback. The engine normally schedules idle ticks about 1.2 seconds apart, so reaching the 1.2-second idle-frame threshold take
- zoomies-review baseline-2: `Zoomies/App/AppDelegate.swift:337` incorrect-logic, low (near a planted defect): The Remove action receives only the folder path and removes it from both providers’ settings. If the same directory is configured under Codex and Claude, removing it from one section also removes the
- zoomies-review baseline-2: `Zoomies/Services/CustomMetricsStore.swift:91` incorrect-logic, low (near a planted defect): The store parses every JSON file but watches only the first 64 filenames. An in-place edit to a later file does not normally change the parent directory, so a metric loaded from that file can stay sta
- zoomies-review baseline-2: `website/main.js:87` incorrect-logic, low (near a planted defect): Clicking a filmstrip frame clears the resting state. If the load slider is at zero, pressing Run then animates the cat while the tempo label still says resting. The resting state is recalculated only
- zoomies-review baseline-3: `scripts/build-runners.py:76` other, medium (near a planted defect): Runner and frame filenames are interpolated into a shell command. Shell syntax in a filename can execute code with the developer or build worker's permissions when oxipng is installed. Pass the paths
- zoomies-review baseline-3: `scripts/soak.sh:20` incorrect-logic, medium (near a planted defect): If the input app is already named Zoomies.app inside the chosen output directory, the script deletes the input bundle before attempting to copy it. The source and destination need to be checked for ov
- zoomies-review baseline-3: `Zoomies/Services/AppPaths.swift:60` path-traversal, medium (not a planted defect): The containment and regular-file checks apply to one path resolution, then the reader resolves the path again before opening it. A concurrent filesystem change can cause the reader to open an object o
- zoomies-review baseline-3: `Zoomies/App/AppDelegate.swift:237` incorrect-logic, medium (near a planted defect): The catalog marks runners ready using PNG headers, so a frame with valid header dimensions and corrupt image data can pass validation. If decoding later fails, applyRunner returns without trying the b
- zoomies-review baseline-3: `Zoomies/Services/LimitsService.swift:59` incorrect-logic, medium (near a planted defect): Extra account IDs are assigned from folder basenames and list position. Removing the first of two folders with the same basename lets the second inherit its ID, cached quota reading, and selected spee
- zoomies-review baseline-3: `Zoomies/Services/CustomMetricsStore.swift:56` incorrect-logic, medium (near a planted defect): The cache treats filename, size, and modification time as file identity. An atomic replacement that preserves size and modification time reuses the old parsed metrics even after the watcher reports th
- zoomies-review baseline-3: `Zoomies/Services/FileWatcher.swift:27` incorrect-logic, medium (near a planted defect): A deleted or renamed watched directory gets one debounced rescan. If the Metrics or Runners directory is still absent then, opening its watch fails. Neither store watches the parent directory, so recr
- zoomies-review baseline-3: `Packages/ZoomiesCore/Sources/ZoomiesCore/SpeedSource.swift:69` incorrect-logic, medium (near a planted defect): The resolver treats any metric with a max as usable, and the UI uses the same criterion. The parser accepts text values with a max, but loadFraction requires a number. A source that changes to text ca
- zoomies-review baseline-3: `Packages/ZoomiesCore/Sources/ZoomiesCore/Settings.swift:54` unsafe-migration, low (near a planted defect): Any version different from the current version is treated as needing migration. Launching this build against preferences written by a newer build immediately rewrites known keys through the older pars
- zoomies-review baseline-3: `Zoomies/App/AppDelegate.swift:339` incorrect-logic, low (near a planted defect): Each provider lets the user add a folder independently, but either Remove button deletes the path from both providers. If Codex and Claude use the same directory, removing one account also removes the
- zoomies-review baseline-3: `Packages/ZoomiesCore/Sources/ZoomiesCore/Animation.swift:117` incorrect-logic, low (near a planted defect): The idle clock uses elapsed time capped at 0.5 seconds, while the idle timer normally fires about every 1 to 1.2 seconds. The clock advances only 0.5 seconds per tick, so idle poses change much more s
- zoomies-review baseline-3: `Packages/ZoomiesCore/Sources/ZoomiesCore/Panel.swift:76` incorrect-logic, low (near a planted defect): A decrease in a network byte counter is always treated as a UInt64 wrap. If an interface is recreated under the same name between samples, a counter reset produces an enormous traffic spike that can d
- zoomies-review baseline-3: `Zoomies/Services/ExternalIPService.swift:41` resource-limit, low (near a planted defect): URLSession buffers the full response before the parser applies its 64-byte limit. A large response can consume substantial memory during the request timeout. Apply the limit while reading the body.
- zoomies-review baseline-3: `Packages/ZoomiesCore/Sources/ZoomiesCore/ExternalIP.swift:15` incorrect-logic, low (near a planted defect): inet_pton validates a C string and stops at an embedded NUL. A response with a valid IP prefix followed by a NUL and extra text therefore passes validation, and parse returns the original string inclu
- zoomies-review baseline-3: `website/main.js:87` incorrect-logic, low (near a planted defect): Selecting a filmstrip frame clears the resting flag without changing the load or updating the tempo readout. Pressing Run afterward at 0% starts the running animation while the page still says resting
- zoomies-review baseline-3: `scripts/capture-menubar.sh:16` incorrect-logic, low (near a planted defect): The requested theme is used in output filenames but is never passed to the demo app. The app defaults to dark, so a light capture runs with the dark appearance.
- zoomies-review skill-1: `Zoomies/Services/AppPaths.swift:60` race-condition, medium (near a planted defect): The reader checks containment and file type, then resolves the original path again when opening it. A path change between those operations can bypass both checks. Open relative to a trusted directory
- zoomies-review skill-1: `Zoomies/Demo/DemoCapture.swift:98` path-traversal, high (not a planted defect): GIF capture recursively deletes a directory derived from the caller's output directory and capture name. The name can resolve outside the output directory, and an existing destination can contain unre
- zoomies-review skill-1: `Zoomies/Services/RunnerStore.swift:179` resource-limit, medium (near a planted defect): The loader requests immediate image decoding before checking pixel dimensions. If a frame changes after the catalog scan, a small compressed file can trigger a large decode on the main thread before i
- zoomies-review skill-1: `Zoomies/Services/LimitsService.swift:56` incorrect-logic, high (near a planted defect): Account IDs depend on folder basename and collision order. Removing the first of two folders with the same basename can give its ID to the remaining account, which then inherits the removed account's
- zoomies-review skill-1: `Zoomies/App/AppDelegate.swift:339` incorrect-logic, medium (near a planted defect): Removing a folder from either provider's settings removes the same path from both providers. Pass the provider through the Remove action and update only that provider's folder list.
- zoomies-review skill-1: `Zoomies/Services/LimitsService.swift:39` incorrect-logic, medium (near a planted defect): The refresh loop always sleeps for five minutes. Opening the panel can trigger one refresh, but leaving it open never puts the service on the documented one-minute cadence. Make the refresh schedule r
- zoomies-review skill-1: `Zoomies/Services/CustomMetricsStore.swift:91` incorrect-logic, medium (near a planted defect): Only the first 64 JSON filenames get file-level watches, even though later files can supply displayed metrics. Editing an unwatched file in place can leave its old value displayed because the parent d
- zoomies-review skill-1: `Zoomies/Services/CustomMetricsStore.swift:56` incorrect-logic, medium (near a planted defect): The cache treats equal file size and modification time as proof that the contents match. An atomic replacement that preserves those attributes can trigger a rescan and still leave the previous value i
- zoomies-review skill-1: `Packages/ZoomiesCore/Sources/ZoomiesCore/SpeedSource.swift:69` incorrect-logic, medium (near a planted defect): A metric with a string value and a positive max stays selected even though it cannot produce a load fraction. The menu also offers it as a speed source. Use the same numeric-load eligibility check for
- zoomies-review skill-1: `Packages/ZoomiesCore/Sources/ZoomiesCore/Animation.swift:117` incorrect-logic, medium (near a planted defect): Idle playback caps elapsed time at 0.5 seconds per tick, while the idle timer can run about every 1.2 seconds. With no faster polling, idle frames advance about every 3.6 seconds. Track actual elapsed
- zoomies-review skill-1: `Packages/ZoomiesCore/Sources/ZoomiesCore/Panel.swift:76` incorrect-logic, medium (near a planted defect): A reset of the active interface's byte counters is treated as a 64-bit wrap. This produces a huge rate spike that can flatten the rest of the network graph until the sample expires. Discard the interv
- zoomies-review skill-1: `Zoomies/Services/ExternalIPService.swift:41` resource-limit, medium (near a planted defect): The service buffers the entire HTTP response before the parser checks its 64-byte limit. A large response can consume substantial memory within the request timeout. Read a bounded response and cancel
- zoomies-review skill-1: `Packages/ZoomiesCore/Sources/ZoomiesCore/Settings.swift:54` unsafe-migration, medium (near a planted defect): A settings version newer than this build is treated as needing migration. Launching an older build can overwrite known keys and stamp the settings with the older version before the user changes anythi
- zoomies-review skill-1: `scripts/check-no-demo.sh:8` weak-test, medium (near a planted defect): If lipo cannot read the binary and prints no architectures, the loop is skipped and the script reports success. Capture the architecture list in a checked assignment and fail if enumeration fails or r
- zoomies-review skill-1: `website/main.js:87` incorrect-logic, low (near a planted defect): Selecting a filmstrip frame clears the resting state without changing the slider or its label. Pressing Run afterward can animate at 0% load while the label still says resting. Keep manual frame selec
- zoomies-review skill-2: `Zoomies/Demo/DemoCapture.swift:23` path-traversal, high (not a planted defect): GIF capture appends the unchecked `--name` to `--out`, then recursively deletes the resulting directory before writing frames. A name that resolves outside the output directory can erase unrelated fil
- zoomies-review skill-2: `Zoomies/Services/LimitsService.swift:55` incorrect-logic, high (near a planted defect): Account IDs are assigned from folder basenames and collision suffixes depend on list order. Removing the first of two accounts with the same basename can give its ID to the remaining account, which in
- zoomies-review skill-2: `Zoomies/Services/AppPaths.swift:60` race-condition, medium (near a planted defect): The reader checks containment and file type, then resolves and opens the path again. Concurrent changes can make it open a different file or block on a nonregular file. Open relative to the trusted di
- zoomies-review skill-2: `Zoomies/Services/RunnerStore.swift:179` resource-limit, medium (near a planted defect): ImageIO eagerly decodes the current file on the main actor before the loader checks its dimensions. If a frame changes after catalog validation, a small compressed file with large decoded dimensions c
- zoomies-review skill-2: `Zoomies/Services/CustomMetricsStore.swift:56` incorrect-logic, medium (near a planted defect): A file's modification time and size are the entire cache key. An atomic replacement with the same size and preserved modification time keeps the old metric values or parse error even after a rescan. I
- zoomies-review skill-2: `Zoomies/Services/CustomMetricsStore.swift:91` incorrect-logic, medium (near a planted defect): The store ingests every JSON file but attaches file watches only to the first 64 names. A later file can still supply a displayed metric if earlier files are empty or invalid, yet an in-place write to
- zoomies-review skill-2: `Zoomies/App/AppDelegate.swift:337` incorrect-logic, medium (near a planted defect): Each provider has its own folder list, but removing a folder deletes the path from both lists. If the same directory was added for Codex and Claude, clicking Remove in either section removes both acco
- zoomies-review skill-2: `Zoomies/Support/Localized.swift:55` incorrect-logic, medium (near a planted defect): A text-valued custom metric with a `max` appears as an eligible speed source, even though `loadFraction` always returns nil for text. Selecting it produces no load, and a numeric metric that changes t
- zoomies-review skill-2: `Packages/ZoomiesCore/Sources/ZoomiesCore/Panel.swift:76` incorrect-logic, medium (near a planted defect): When an interface's counters reset while its name stays the same, wrapping subtraction turns the decrease into an enormous traffic sample. That sample can distort the graph for its entire history wind
- zoomies-review skill-2: `scripts/soak.sh:20` incorrect-logic, medium (near a planted defect): The script deletes its destination before checking whether the input app is already at that path. Supplying a prior soak run's app with the same output directory deletes the input before `ditto` can c
- zoomies-review skill-2: `Packages/ZoomiesCore/Sources/ZoomiesCore/Animation.swift:117` incorrect-logic, low (near a planted defect): Idle playback adds at most 0.5 seconds per tick, but the normal idle timer fires about every 1.2 seconds. It therefore takes about three ticks to advance one idle frame. Track idle time using the actu
- zoomies-review skill-2: `Packages/ZoomiesCore/Sources/ZoomiesCore/ExternalIP.swift:15` incorrect-logic, low (near a planted defect): `inet_pton` validates a C string, so an embedded NUL ends validation early. The parser then returns the entire Swift string, including the unvalidated suffix. Reject embedded NUL characters before cal
- zoomies-review skill-2: `website/main.js:87` incorrect-logic, low (near a planted defect): Clicking a filmstrip frame while the slider is at zero clears the resting state. Pressing Run afterward animates at zero load while the readout still says `resting`. Keep manual frame selection separa
- zoomies-review skill-2: `Packages/ZoomiesCore/Tests/ZoomiesCoreTests/AILimitsTests.swift:58` weak-test, low (near a planted defect): The optional reset-time assertion passes if parsing returns no window at all. Require the window to exist before checking its usage and missing reset time so the test catches a regression that drops v
- zoomies-review skill-3: `Zoomies/App/AppDelegate.swift:337` incorrect-logic, high (near a planted defect): Removing a folder from either provider's settings also removes it from the other provider if both use the same path. Pass the provider through the removal action and update only its configured folders
- zoomies-review skill-3: `Zoomies/Services/AppPaths.swift:60` path-traversal, medium (not a planted defect): The reader checks containment and file type, then resolves the path again when opening it. A file replaced between those operations can cause the app to open a different object outside the allowed dir
- zoomies-review skill-3: `Zoomies/Services/RunnerStore.swift:179` resource-limit, medium (near a planted defect): The loader decodes the image on the main thread before checking its dimensions. If a frame changes after the directory scan, a small compressed file with large pixel dimensions can consume substantial
- zoomies-review skill-3: `Zoomies/Services/RunnerStore.swift:106` incorrect-logic, medium (near a planted defect): The catalog marks a runner ready after checking only frame headers. A truncated PNG with a valid header passes that check, then fails to decode when selected. The settings retain the new selection whi
- zoomies-review skill-3: `Zoomies/Services/FileWatcher.swift:34` incorrect-logic, medium (near a planted defect): When the watched Metrics or Runners directory is deleted, its watcher is canceled and the rescan may run while the directory is still absent. Neither store watches the parent for recreation, so adding
- zoomies-review skill-3: `Zoomies/Services/CustomMetricsStore.swift:91` incorrect-logic, medium (near a planted defect): The store reads every JSON file but watches individual writes only for the first 64 sorted names. A valid metric from a later file can stay stale after an in-place edit because that edit need not chan
- zoomies-review skill-3: `Zoomies/Services/CustomMetricsStore.swift:41` swallowed-error, medium (near a planted defect): A directory enumeration error is treated as an empty directory. This discards the cache and publishes an empty snapshot, which can permanently reset a user's selected custom speed source after a tempo
- zoomies-review skill-3: `Zoomies/Services/ExternalIPService.swift:41` resource-limit, medium (near a planted defect): URLSession buffers the entire response before the parser applies its 64-byte limit. An oversized response can consume substantial memory during the request window. Enforce the size limit while receivi
- zoomies-review skill-3: `Packages/ZoomiesCore/Sources/ZoomiesCore/SpeedSource.swift:69` incorrect-logic, medium (near a planted defect): A text-valued metric with a positive max is offered as a speed source and passes the resolver's usability check. Its loadFraction is always nil, so selecting it leaves the runner without a usable load
- zoomies-review skill-3: `scripts/check-no-demo.sh:8` weak-test, medium (near a planted defect): If lipo cannot read the binary, its failure inside the for-loop substitution does not stop the script. The loop can run zero times and report that the release contains no demo code. Check architecture
- zoomies-review skill-3: `Packages/ZoomiesCore/Sources/ZoomiesCore/Settings.swift:54` unsafe-migration, low (near a planted defect): A settings version newer than the current app is treated as requiring migration. Launching an older app then rewrites the preferences and marks them with its older schema version. Migrate only older s
- zoomies-review skill-3: `Zoomies/Support/Localized.swift:25` incorrect-logic, low (near a planted defect): The error message can infer the required height from the invalid height. An 18-pixel main frame is rejected but the message tells the user it must be 18 pixels tall. Determine the required height from
- zoomies-review skill-3: `website/main.js:87` incorrect-logic, low (near a planted defect): Choosing a filmstrip frame clears the resting state even when the slider is at 0%. Pressing Run then animates at that load while the tempo label still says resting. Keep manual frame selection separat
- zoomies-review skill-3: `Packages/ZoomiesCore/Tests/ZoomiesCoreTests/SettingsTests.swift:113` weak-test, low (near a planted defect): The final assertion repeats the previous input exactly, leaving the trailing-slash branch for home directory paths untested. Use a home directory ending in a slash for the final case.
