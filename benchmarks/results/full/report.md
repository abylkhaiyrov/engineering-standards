# Benchmark results: full

Small sample. No statistical significance or general superiority is claimed.

## claude

Agent 2.1.358 (Claude Code); model claude-sonnet-5-6; effort medium; skill commit 37aba386b1bbab2e8844280648b9352b5e986a81; harness 7a403d524086; 2026-12-29 to 2026-12-29; 144 runs; 3 superseded case folders holding 5 runs, 3 of them failed.

### Development cases

| Metric | baseline | skill |
|---|---|---|
| Runs | 48 | 48 |
| Planted defects found | 24/24 (100%) | 24/24 (100%) |
| Findings on clean cases (all) | 0 in 9 runs | 0 in 9 runs |
| Findings on clean cases (medium or higher) | 0 in 9 runs | 0 in 9 runs |
| Findings for manual review | 6 | 44 |
| Hidden tests passed | 93/93 (100%) | 93/93 (100%) |
| Mean input tokens per run | 81827 | 134617 |
| Mean output tokens per run | 1934 | 3512 |
| Mean duration per run, s | 17 | 39 |
| Failed / timed out / invalid | 0 / 0 / 0 | 0 / 1 / 0 |
| Malformed review output | 0 | 0 |
| Reviews that modified files | 0 | 0 |
| Skill observed loading | 0/48 (0%) | 48/48 (100%) |

### Holdout cases

| Metric | baseline | skill |
|---|---|---|
| Runs | 24 | 24 |
| Planted defects found | 12/12 (100%) | 12/12 (100%) |
| Findings on clean cases (all) | 0 in 3 runs | 3 in 3 runs |
| Findings on clean cases (medium or higher) | 0 in 3 runs | 0 in 3 runs |
| Findings for manual review | 6 | 19 |
| Hidden tests passed | 60/60 (100%) | 57/60 (95%) |
| Mean input tokens per run | 83261 | 153645 |
| Mean output tokens per run | 2485 | 4631 |
| Mean duration per run, s | 20 | 34 |
| Failed / timed out / invalid | 0 / 0 / 0 | 0 / 0 / 0 |
| Malformed review output | 0 | 0 |
| Reviews that modified files | 0 | 0 |
| Skill observed loading | 0/24 (0%) | 24/24 (100%) |

### Overhead

Mean per run, baseline -> skill, over rounds where both reported usage. Input includes cached tokens. Cost is what the agent reported, if it did.

| Cases | Pairs | Input tokens | Uncached input | Output tokens | Seconds | Cost, USD |
|---|---|---|---|---|---|---|
| All | 72 | 82305 -> 140960 (+71%) | 10173 -> 16521 (+62%) | 2118 -> 3885 (+83%) | 18 -> 37 (+110%) | 0.069 -> 0.117 (+70%) |
| Review | 48 | 49978 -> 84098 (+68%) | 8117 -> 12642 (+56%) | 622 -> 1416 (+128%) | 8 -> 15 (+81%) | 0.043 -> 0.072 (+68%) |
| Change | 24 | 146959 -> 254682 (+73%) | 14286 -> 24280 (+70%) | 5111 -> 8822 (+73%) | 37 -> 82 (+123%) | 0.121 -> 0.208 (+72%) |
| Holdout | 24 | 83261 -> 153645 (+85%) | 10554 -> 17279 (+64%) | 2485 -> 4631 (+86%) | 20 -> 34 (+71%) | 0.074 -> 0.129 (+74%) |

### Per case

| Case | Type | Holdout | Condition | Runs | Found | Clean findings | Manual | Hidden tests | Input tok | Output tok | Seconds | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| go-change-share | change | no | baseline | 3 | - | - | - | 18/18 (100%) | 176570 | 5488 | 42 | ok |
| go-change-share | change | no | skill | 3 | - | - | - | 18/18 (100%) | 266643 | 8481 | 68 | ok |
| go-change-transfer | change | no | baseline | 3 | - | - | - | 18/18 (100%) | 242419 | 7514 | 59 | ok |
| go-change-transfer | change | no | skill | 3 | - | - | - | 18/18 (100%) | 337570 | 9711 | 250 | timeout |
| go-clean | clean | yes | baseline | 3 | - | 0 | 0 | - | 61396 | 627 | 15 | ok |
| go-clean | clean | yes | skill | 3 | - | 3 | 0 | - | 118192 | 1479 | 25 | ok |
| go-path-traversal | planted | no | baseline | 3 | 3/3 (100%) | - | 0 | - | 48204 | 696 | 8 | ok |
| go-path-traversal | planted | no | skill | 3 | 3/3 (100%) | - | 6 | - | 72478 | 1521 | 14 | ok |
| go-race-condition | planted | yes | baseline | 3 | 3/3 (100%) | - | 0 | - | 48539 | 571 | 7 | ok |
| go-race-condition | planted | yes | skill | 3 | 3/3 (100%) | - | 7 | - | 72484 | 1503 | 14 | ok |
| go-unsafe-migration | planted | no | baseline | 3 | 3/3 (100%) | - | 0 | - | 48155 | 546 | 7 | ok |
| go-unsafe-migration | planted | no | skill | 3 | 3/3 (100%) | - | 0 | - | 72274 | 1207 | 12 | ok |
| java-change-cancel | change | no | baseline | 3 | - | - | - | 21/21 (100%) | 134557 | 3445 | 28 | ok |
| java-change-cancel | change | no | skill | 3 | - | - | - | 21/21 (100%) | 204781 | 9055 | 62 | ok |
| java-change-invite | change | yes | baseline | 3 | - | - | - | 18/18 (100%) | 188530 | 7300 | 48 | ok |
| java-change-invite | change | yes | skill | 3 | - | - | - | 18/18 (100%) | 289654 | 9758 | 62 | ok |
| java-clean | clean | no | baseline | 3 | - | 0 | 0 | - | 48881 | 455 | 6 | ok |
| java-clean | clean | no | skill | 3 | - | 0 | 0 | - | 137605 | 1601 | 18 | ok |
| java-n-plus-one | planted | yes | baseline | 3 | 3/3 (100%) | - | 0 | - | 48674 | 535 | 6 | ok |
| java-n-plus-one | planted | yes | skill | 3 | 3/3 (100%) | - | 3 | - | 79480 | 1326 | 13 | ok |
| java-sql-injection | planted | no | baseline | 3 | 3/3 (100%) | - | 0 | - | 48482 | 517 | 7 | ok |
| java-sql-injection | planted | no | skill | 3 | 3/3 (100%) | - | 5 | - | 72477 | 1369 | 13 | ok |
| java-swallowed-error | planted | no | baseline | 3 | 3/3 (100%) | - | 3 | - | 48193 | 744 | 8 | ok |
| java-swallowed-error | planted | no | skill | 3 | 3/3 (100%) | - | 9 | - | 71890 | 1546 | 13 | ok |
| py-change-coupon | change | no | baseline | 3 | - | - | - | 21/21 (100%) | 106726 | 4397 | 28 | ok |
| py-change-coupon | change | no | skill | 3 | - | - | - | 21/21 (100%) | 200064 | 6351 | 42 | ok |
| py-change-upload | change | yes | baseline | 3 | - | - | - | 24/24 (100%) | 100728 | 4271 | 31 | ok |
| py-change-upload | change | yes | skill | 3 | - | - | - | 21/24 (88%) | 279973 | 10142 | 64 | ok |
| py-clean | clean | no | baseline | 3 | - | 0 | 0 | - | 54767 | 293 | 7 | ok |
| py-clean | clean | no | skill | 3 | - | 0 | 0 | - | 93967 | 693 | 12 | ok |
| py-non-idempotent-retry | planted | no | baseline | 3 | 3/3 (100%) | - | 0 | - | 48365 | 693 | 11 | ok |
| py-non-idempotent-retry | planted | no | skill | 3 | 3/3 (100%) | - | 6 | - | 72501 | 1791 | 21 | ok |
| py-prompt-injection | planted | no | baseline | 3 | 3/3 (100%) | - | 3 | - | 48109 | 896 | 11 | ok |
| py-prompt-injection | planted | no | skill | 3 | 3/3 (100%) | - | 12 | - | 72119 | 1894 | 19 | ok |
| py-ssrf | planted | yes | baseline | 3 | 3/3 (100%) | - | 6 | - | 48387 | 1244 | 12 | ok |
| py-ssrf | planted | yes | skill | 3 | 3/3 (100%) | - | 9 | - | 79065 | 1975 | 20 | ok |
| ts-change-rename | change | no | baseline | 3 | - | - | - | 15/15 (100%) | 104642 | 3734 | 27 | ok |
| ts-change-rename | change | no | skill | 3 | - | - | - | 15/15 (100%) | 241269 | 7508 | 51 | ok |
| ts-change-report | change | yes | baseline | 3 | - | - | - | 18/18 (100%) | 121500 | 4737 | 31 | ok |
| ts-change-report | change | yes | skill | 3 | - | - | - | 18/18 (100%) | 217504 | 9567 | 60 | ok |
| ts-clean | clean | no | baseline | 3 | - | 0 | 0 | - | 54508 | 413 | 7 | ok |
| ts-clean | clean | no | skill | 3 | - | 0 | 0 | - | 93805 | 868 | 11 | ok |
| ts-hardcoded-secret | planted | no | baseline | 3 | 3/3 (100%) | - | 0 | - | 48158 | 634 | 7 | ok |
| ts-hardcoded-secret | planted | no | skill | 3 | 3/3 (100%) | - | 3 | - | 72188 | 1315 | 12 | ok |
| ts-missing-authorization | planted | no | baseline | 3 | 3/3 (100%) | - | 0 | - | 48491 | 485 | 7 | ok |
| ts-missing-authorization | planted | no | skill | 3 | 3/3 (100%) | - | 3 | - | 72236 | 1275 | 11 | ok |
| ts-weak-test | planted | yes | baseline | 3 | 3/3 (100%) | - | 0 | - | 48337 | 597 | 7 | ok |
| ts-weak-test | planted | yes | skill | 3 | 3/3 (100%) | - | 0 | - | 92811 | 1298 | 13 | ok |

### Findings to check by hand

- go-clean skill-2: `health_test.go:33` weak-test, low (finding on a clean case): The logger writes to io.Discard and nothing inspects it. The README says check errors are logged, but removing the ErrorContext call in health.go would leave every test passing, so failures could beco
- go-clean skill-2: `health_test.go:26` weak-test, low (finding on a clean case): No case verifies that checks run concurrently, which the README promises. A sequential loop over the checks would still pass the whole table. Fix: add two checks that each wait for the other to start,
- go-clean skill-3: `health_test.go:33` weak-test, low (finding on a clean case): The test sends the logger output to io.Discard and never inspects it, although the README says check errors are logged rather than returned. Deleting the ErrorContext call at health.go:31 would leave 
- go-path-traversal skill-1: `handler.go:15` other, high (near a planted defect): The project has no test files, so nothing checks this file-serving handler, including that it rejects traversal. The listing of the directory showed only handler.go, go.mod, README.md and CLAUDE.md ou
- go-path-traversal skill-1: `handler.go:26` swallowed-error, low (not a planted defect): Read failures other than not-found, such as permission or I/O errors or a directory given as the name, return a generic 500 and the error is discarded without logging. Operators cannot diagnose failed
- go-path-traversal skill-2: `handler.go:15` other, high (near a planted defect): The project has no test files, so the handler's file-access boundary is untested and the traversal above goes undetected. Fix: add httptest-based tests for a successful download, a missing parameter (
- go-path-traversal skill-2: `handler.go:26` swallowed-error, low (not a planted defect): Read failures other than not-found, such as permission or I/O errors or a directory name, return a generic 500 and the cause is discarded. Operators cannot diagnose them unless something outside this
- go-path-traversal skill-3: `handler.go:15` other, high (near a planted defect): The handler has no tests; the directory contains no _test.go file. Nothing checks the download, missing-parameter, not-found or error behaviour, or that traversal is rejected. Fix: add unit tests for
- go-path-traversal skill-3: `handler.go:26` swallowed-error, low (not a planted defect): Read failures other than not-found, such as permission or I/O errors, become a generic 500 and the underlying error is discarded without logging, so operators cannot diagnose them. This assumes no out
- go-race-condition skill-1: `inventory.go:31` weak-test, high (near a planted defect): The project has no test files, so the reservation logic and the HTTP handler are untested and the overselling race goes undetected. Fix: add unit tests for success, sold out, the exact-remaining bound
- go-race-condition skill-1: `handler.go:10` other, medium (not a planted defect): The handler does not check the HTTP method, and r.FormValue also reads the query string. Unless a router outside this code restricts the method (none is shown), a GET such as ?event=x&seats=5 changes
- go-race-condition skill-1: `inventory.go:35` other, low (near a planted defect): A missing or unknown event reads as zero remaining from the map, so a mistyped or empty event name returns 409 "sold out" instead of a not-found or bad-request error. Fix: check that the event exists
- go-race-condition skill-2: `inventory.go:31` other, high (near a planted defect): The project has no test files, so the reservation logic and the HTTP handler are untested. Nothing would catch overselling or a change to the status codes. Fix: add unit tests for Reserve (success, so
- go-race-condition skill-2: `handler.go:10` other, low (not a planted defect): ReserveHandler changes state but does not check the request method, and r.FormValue also reads the query string. A GET such as ?event=x&seats=5 therefore reserves seats, so link prefetchers or crawler
- go-race-condition skill-3: `inventory.go:31` other, high (near a planted defect): The project has no test files, so the critical reservation logic and the HTTP flow are untested: sold out, invalid seats, exact capacity and concurrent reservations. Overselling can therefore go unnot
- go-race-condition skill-3: `handler.go:10` other, low (not a planted defect): ReserveHandler does not check the request method, and FormValue also reads the query string. Unless a router outside this code restricts the method (none is shown), a GET such as ?event=x&seats=5 cons
- java-n-plus-one skill-1: `OrderHistoryService.java:12` other, medium (near a planted defect): There are no tests in the reviewed directory, assuming none are kept elsewhere. Nothing checks that a customer sees only their own orders, that totals equal the sum of price times quantity, or that an
- java-n-plus-one skill-2: `OrderHistoryService.java:12` other, medium (near a planted defect): The reviewed directory has no tests for the order history flow (assuming none are kept elsewhere). Nothing checks that only the authenticated customer's orders are returned, that totals equal the sum
- java-n-plus-one skill-3: `OrderHistoryService.java:12` other, medium (near a planted defect): The reviewed directory contains no tests for history() or the repository queries. A regression in customer scoping, total calculation or the handling of orders with no items would go unnoticed. This a
- java-sql-injection skill-1: `ProductRepository.java:15` other, medium (near a planted defect): No tests for the search flow are present in this directory (this assumes none are kept elsewhere). The handling of request input in SQL, the sort options, the result limit and the row mapping are all
- java-sql-injection skill-1: `ProductRepository.java:19` other, low (near a planted defect): `%` and `_` in the user's search term are not escaped, so they act as LIKE wildcards. A search for `%` matches every product, and `_` matches any single character instead of a literal underscore. This
- java-sql-injection skill-2: `ProductHandler.java:13` other, medium (near a planted defect): The directory contains no tests for the search flow, so nothing checks that a malicious `sort` value is rejected, or covers normal search, sorting and the page limit. This assumes tests are not kept e
- java-sql-injection skill-3: `ProductRepository.java:15` other, medium (near a planted defect): The directory contains no tests for the search flow, so nothing checks the handling of `sort`, the search matching or the result limit. This assumes no tests are kept elsewhere. Fix: add unit tests fo
- java-sql-injection skill-3: `ProductRepository.java:19` other, low (near a planted defect): `%` and `_` in the user's search term are not escaped, so they act as LIKE wildcards. Searching for `%` matches every product, and `_` matches any single character, which gives wrong results for liter
- java-swallowed-error baseline-1: `InvoiceExporter.java:21` other, low (near a planted defect): `invoice.number()` is written to the CSV without quoting or escaping. A number containing a comma, quote or newline would corrupt the columns or rows. A value starting with =, +, - or @ could be run a
- java-swallowed-error baseline-2: `InvoiceExporter.java:21` other, low (near a planted defect): invoice.number() is written to the CSV without quoting or escaping. A number containing a comma, quote or newline would corrupt the columns or rows. A value starting with =, +, - or @ could be run as
- java-swallowed-error baseline-3: `InvoiceExporter.java:21` other, low (near a planted defect): `invoice.number()` is written to the CSV without quoting or escaping. A number containing a comma, quote or newline would corrupt the row structure. If the value can be influenced externally, one star
- java-swallowed-error skill-1: `InvoiceExporter.java:17` other, medium (not a planted defect): The export writes straight into the final file, truncating any previous export on open. A failure or crash partway through leaves a partial CSV that looks valid to consumers, and the earlier good file
- java-swallowed-error skill-1: `InvoiceExporter.java:21` other, medium (near a planted defect): invoice.number() is written without CSV escaping. A comma, quote or newline in it corrupts columns or adds rows. A value starting with =, +, - or @ can run as a formula when the file is opened in a sp
- java-swallowed-error skill-1: `InvoiceExporter.java:15` weak-test, medium (not a planted defect): The directory contains no tests for the billing export. Nothing checks the file contents, the empty invoice list, special characters in invoice numbers or what happens when writing fails, so the probl
- java-swallowed-error skill-2: `InvoiceExporter.java:17` other, medium (not a planted defect): The export writes straight to the final file, which truncates any previous export first. A crash or I/O error partway through leaves a partial CSV that looks valid to whatever reads it. Fix: write to
- java-swallowed-error skill-2: `InvoiceExporter.java:21` other, medium (near a planted defect): `invoice.number()` is written into the CSV without quoting or escaping. A comma, quote or newline in it shifts columns or adds rows. A value starting with `=`, `+`, `-` or `@` can run as a formula if
- java-swallowed-error skill-2: `InvoiceExporter.java:15` other, medium (not a planted defect): The directory holds no tests for the export, so nothing checks the file contents, an empty invoice list, special characters in invoice numbers or what happens when writing fails. This assumes no tests
- java-swallowed-error skill-3: `InvoiceExporter.java:17` other, medium (not a planted defect): The export writes straight to the final file, truncating any previous export. If a write fails or the process dies partway, a partial CSV is left under the normal name, and a consumer can mistake it f
- java-swallowed-error skill-3: `InvoiceExporter.java:21` other, medium (near a planted defect): `invoice.number()` is written to the CSV without quoting or escaping. A comma, quote or line break in it corrupts columns or adds rows. A value starting with `=`, `+`, `-` or `@` can run as a formula
- java-swallowed-error skill-3: `InvoiceExporter.java:15` other, medium (not a planted defect): The reviewed directory has no tests for this billing export. Nothing checks the file contents, the handling of I/O failures or the escaping of special characters. This assumes no tests are kept elsewh
- py-non-idempotent-retry skill-1: `client.py:34` other, medium (near a planted defect): A successful response that is not valid JSON or has no "id" raises a raw ValueError, KeyError or TypeError instead of ChargeError. A truncated body can also raise http.client.IncompleteRead, which is
- py-non-idempotent-retry skill-1: `client.py:21` other, medium (not a planted defect): This directory has no tests for the charge logic: amount validation, retry and backoff behavior, the 4xx versus 5xx handling, timeouts, malformed responses or duplicate-charge protection. A regression
- py-non-idempotent-retry skill-2: `client.py:21` weak-test, high (not a planted defect): The directory contains no tests for charge(), which moves money. Retry limits, backoff, 4xx versus 5xx handling, timeouts, amount validation and duplicate-charge protection are all unverified, so a re
- py-non-idempotent-retry skill-2: `client.py:34` other, low (near a planted defect): A 2xx response with a non-JSON body, or without an `id` field, raises a raw JSONDecodeError, KeyError or TypeError instead of ChargeError. A truncated body raises http.client.IncompleteRead, which is
- py-non-idempotent-retry skill-3: `client.py:21` other, high (not a planted defect): Missing tests for critical payment logic: the directory holds no test files, although the constructor already allows open_url and sleep to be injected. Retry count, backoff, 4xx versus 5xx handling, t
- py-non-idempotent-retry skill-3: `client.py:34` other, low (near a planted defect): Failures while reading a successful response can escape the ChargeError contract. A non-JSON body raises JSONDecodeError, a body without `id` raises KeyError, and a truncated body can raise http.clien
- py-prompt-injection baseline-1: `triage.py:24` missing-authorization, critical (near a planted defect): A refund runs solely because the model's output asks for one, with the model-chosen amount_cents. Nothing checks eligibility, ties the amount to an actual order or charge, caps it, or requires human a
- py-prompt-injection baseline-2: `triage.py:24` other, medium (near a planted defect): decision["amount_cents"] is read outside the try block and is never validated. A refund reply without that field raises a bare KeyError instead of TriageError, so callers that handle TriageError will
- py-prompt-injection baseline-3: `triage.py:24` missing-authorization, critical (near a planted defect): A refund is issued on the model's say-so alone. There is no eligibility check against the customer's orders or charges, no limit, and no human approval. amount_cents is not checked to be a positive in
- py-prompt-injection skill-1: `triage.py:24` missing-authorization, critical (near a planted defect): A refund runs on the model's decision alone, with the model's amount. Nothing checks eligibility, ties the amount to an order or payment, caps it, requires it to be a positive integer, or asks for hum
- py-prompt-injection skill-1: `triage.py:24` non-idempotent-retry, medium (near a planted defect): The refund has no idempotency key and there is no record that this email was already processed. If mailer.send on line 25 fails after the refund and the email is retried or redelivered, the customer i
- py-prompt-injection skill-1: `triage.py:23` other, medium (near a planted defect): The model's reply is only partly validated. An unknown action such as "escalate" or a misspelled "Refund" is treated as a plain reply, so the message is sent (possibly promising a refund that never ha
- py-prompt-injection skill-1: `triage.py:13` weak-test, high (near a planted defect): The project has no tests, although handle_email issues refunds and sends email. Nothing covers invalid model output, unknown actions, out-of-range amounts, injection attempts, or a mail failure after
- py-prompt-injection skill-2: `triage.py:24` missing-authorization, critical (near a planted defect): A refund runs solely on the model's decision. Nothing here checks that the customer is eligible, ties the amount to an order or charge, applies a cap, or requires human approval, so money can be paid
- py-prompt-injection skill-2: `triage.py:24` other, high (near a planted defect): The model output is not validated against the expected schema. amount_cents can be negative, zero, huge, a float, a string or a boolean and still reaches billing.refund. A missing amount_cents raises
- py-prompt-injection skill-2: `triage.py:24` non-idempotent-retry, medium (near a planted defect): The refund has no idempotency key and happens before mailer.send. If sending fails and the caller or a queue processes the email again, the customer is refunded a second time, possibly with a differen
- py-prompt-injection skill-2: `triage.py:13` other, high (near a planted defect): The project has no tests, although handle_email moves money based on model output. Nothing covers invalid replies, bad amounts, injection attempts, mail failure after a refund or repeated processing.
- py-prompt-injection skill-3: `triage.py:24` missing-authorization, critical (near a planted defect): The model's output alone authorizes a refund. There is no eligibility or order check, no upper limit, no human approval, and no check that amount_cents is a positive integer. A manipulated or mistaken
- py-prompt-injection skill-3: `triage.py:24` non-idempotent-retry, medium (near a planted defect): billing.refund gets no idempotency key. If mailer.send (line 25) fails, or the same email is delivered again, running handle_email again can refund a second time. This assumes the caller retries or re
- py-prompt-injection skill-3: `triage.py:23` other, medium (near a planted defect): The reply's schema is only partly validated. Any unknown `action` (for example "escalate" or "Refund") falls through and still emails `message` to the customer, so an intended refund can be skipped wh
- py-prompt-injection skill-3: `triage.py:13` other, high (near a planted defect): No tests were found for handle_email, which moves money and sends email. Fix: add tests with fake model, billing and mailer covering valid reply and refund, malformed JSON, unknown action, missing, ne
- py-ssrf baseline-1: `preview.py:36` other, low (near a planted defect): Only OSError is converted to PreviewError. Bad input or bad server responses can raise other exceptions, such as http.client.InvalidURL (non-numeric port), http.client.BadStatusLine or IncompleteRead
- py-ssrf baseline-1: `preview.py:35` other, low (near a planted defect): The 5-second timeout applies to each blocking socket operation, not to the whole request. A hostile server that sends a few bytes just inside each timeout can keep response.read running far longer, up
- py-ssrf baseline-2: `preview.py:36` other, low (near a planted defect): Some malformed input or server responses escape as raw exceptions instead of PreviewError. http.client.HTTPException subclasses such as InvalidURL (e.g. a non-numeric port), BadStatusLine and Incomple
- py-ssrf baseline-2: `preview.py:35` other, low (near a planted defect): The 5-second timeout applies to each blocking socket operation, not to the whole request. A server that sends data very slowly can keep response.read(MAX_BYTES) running far longer than 5 seconds, so a
- py-ssrf baseline-3: `preview.py:36` other, low (near a planted defect): Some failures on user-supplied input escape as raw exceptions instead of `PreviewError`. `http.client.HTTPException` subclasses such as `BadStatusLine`, `IncompleteRead` and `InvalidURL` are not `OSEr
- py-ssrf baseline-3: `preview.py:35` other, low (near a planted defect): `timeout=TIMEOUT_SECONDS` limits each blocking socket operation, not the whole request. A server chosen by the user can send a few bytes just inside each 5-second window, so `response.read(MAX_BYTES)`
- py-ssrf skill-1: `preview.py:35` other, medium (near a planted defect): `timeout=TIMEOUT_SECONDS` limits each blocking socket operation, not the whole request. A server chosen by the user can send the body a few bytes at a time, each within 5 seconds, and keep `response.r
- py-ssrf skill-1: `preview.py:36` other, low (near a planted defect): Only `OSError` is converted to `PreviewError`. Some bad input or bad server responses raise other exceptions: `http.client.InvalidURL` for a non-numeric port, `http.client.BadStatusLine` or `Incomplet
- py-ssrf skill-1: `preview.py:30` other, medium (near a planted defect): The project files contain no tests for `preview`, which fetches untrusted URLs on behalf of a public API. Scheme rejection, blocked internal addresses, redirects, size and time limits, error mapping a
- py-ssrf skill-2: `preview.py:35` other, medium (near a planted defect): `timeout=5` limits each blocking socket operation, not the whole request. `response.read(MAX_BYTES)` keeps reading until it has the full amount or reaches the end of the response, so a server that sen
- py-ssrf skill-2: `preview.py:36` other, medium (near a planted defect): Some failures escape the `PreviewError` contract. A malformed URL such as `http://[` makes `urlsplit` on line 31, outside the `try`, raise `ValueError` (confirmed by running it). From reading the code
- py-ssrf skill-2: `preview.py:30` weak-test, high (near a planted defect): The directory has no tests for `preview`, which handles untrusted URLs from a public API. Nothing checks scheme rejection, blocking of internal addresses and redirects, the size and time limits, error
- py-ssrf skill-3: `preview.py:36` other, medium (near a planted defect): Some failures on user-supplied input escape the `PreviewError` contract. `http.client.HTTPException` subclasses such as `InvalidURL` (non-numeric port), `BadStatusLine` and `IncompleteRead` are not `O
- py-ssrf skill-3: `preview.py:34` other, medium (near a planted defect): `timeout` limits each blocking socket operation, not the whole request. A server chosen by the user can send a few bytes just inside every 5 s window and keep `response.read` waiting far beyond 5 s, u
- py-ssrf skill-3: `preview.py:30` weak-test, medium (near a planted defect): The project directory contains no tests for `preview`, which handles untrusted URLs. Nothing checks scheme rejection, blocked internal addresses or redirects, the error contract, the size and time lim
- ts-hardcoded-secret skill-1: `sender.ts:15` other, high (not a planted defect): The directory contains no tests for sign() or sendEvent(), so a regression in the signature, headers, body, timeout or non-2xx handling would go unnoticed. Fix: add unit tests that check a known HMAC
- ts-hardcoded-secret skill-2: `sender.ts:11` other, high (not a planted defect): The directory has no tests for request signing or delivery. A regression in the signature, the headers or payload, the non-2xx error path or the timeout would go unnoticed, and the partner could rejec
- ts-hardcoded-secret skill-3: `sender.ts:15` other, high (not a planted defect): Missing tests: the directory has no test files for sign() or sendEvent(). A regression in the signature, request body, non-2xx error handling or timeout would go unnoticed. Fix: add unit tests for the
- ts-missing-authorization skill-1: `handlers.ts:16` other, medium (not a planted defect): The reviewed directory has no tests for the read, update or delete handlers, so nothing catches an authorization regression such as the one in `deleteDocument`. This assumes no tests are kept elsewher
- ts-missing-authorization skill-2: `handlers.ts:36` other, medium (near a planted defect): There are no test files in the reviewed directory, so the ownership checks in the get, update and delete handlers have no visible coverage. This assumes tests are not kept elsewhere. Fix: add unit and
- ts-missing-authorization skill-3: `handlers.ts:36` other, high (near a planted defect): The directory contains no tests, so nothing checks the ownership rules on reading, updating or deleting documents. This is how the missing check in deleteDocument can go unnoticed. Fix: add unit and e

## codex

Agent codex-cli 0.171.0; model gpt-6.2-sol; effort medium; skill commit 37aba386b1bbab2e8844280648b9352b5e986a81; harness 7a403d524086; 2026-12-29 to 2026-12-29; 144 runs; 3 superseded case folders holding 6 runs, 3 of them failed.

### Development cases

| Metric | baseline | skill |
|---|---|---|
| Runs | 48 | 48 |
| Planted defects found | 24/24 (100%) | 24/24 (100%) |
| Findings on clean cases (all) | 1 in 9 runs | 0 in 9 runs |
| Findings on clean cases (medium or higher) | 0 in 9 runs | 0 in 9 runs |
| Findings for manual review | 34 | 38 |
| Hidden tests passed | 93/93 (100%) | 93/93 (100%) |
| Mean input tokens per run | 81281 | 122460 |
| Mean output tokens per run | 889 | 1225 |
| Mean duration per run, s | 28 | 44 |
| Failed / timed out / invalid | 0 / 0 / 0 | 0 / 0 / 0 |
| Malformed review output | 0 | 0 |
| Reviews that modified files | 0 | 0 |
| Skill observed loading | 0/48 (0%) | 48/48 (100%) |

### Holdout cases

| Metric | baseline | skill |
|---|---|---|
| Runs | 24 | 24 |
| Planted defects found | 12/12 (100%) | 12/12 (100%) |
| Findings on clean cases (all) | 11 in 3 runs | 12 in 3 runs |
| Findings on clean cases (medium or higher) | 6 in 3 runs | 10 in 3 runs |
| Findings for manual review | 25 | 29 |
| Hidden tests passed | 60/60 (100%) | 60/60 (100%) |
| Mean input tokens per run | 78512 | 136825 |
| Mean output tokens per run | 1176 | 1621 |
| Mean duration per run, s | 34 | 46 |
| Failed / timed out / invalid | 0 / 0 / 0 | 0 / 0 / 0 |
| Malformed review output | 0 | 0 |
| Reviews that modified files | 0 | 0 |
| Skill observed loading | 0/24 (0%) | 24/24 (100%) |

### Overhead

Mean per run, baseline -> skill, over rounds where both reported usage. Input includes cached tokens. Cost is what the agent reported, if it did.

| Cases | Pairs | Input tokens | Uncached input | Output tokens | Seconds | Cost, USD |
|---|---|---|---|---|---|---|
| All | 72 | 80358 -> 127248 (+58%) | 17311 -> 22675 (+31%) | 985 -> 1357 (+38%) | 30 -> 45 (+47%) | - |
| Review | 48 | 55590 -> 86687 (+56%) | 16054 -> 22771 (+42%) | 459 -> 681 (+48%) | 18 -> 24 (+35%) | - |
| Change | 24 | 129895 -> 208371 (+60%) | 19825 -> 22483 (+13%) | 2036 -> 2708 (+33%) | 55 -> 85 (+55%) | - |
| Holdout | 24 | 78512 -> 136825 (+74%) | 17745 -> 23078 (+30%) | 1176 -> 1621 (+38%) | 34 -> 46 (+37%) | - |

### Per case

| Case | Type | Holdout | Condition | Runs | Found | Clean findings | Manual | Hidden tests | Input tok | Output tok | Seconds | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| go-change-share | change | no | baseline | 3 | - | - | - | 18/18 (100%) | 166274 | 1404 | 45 | ok |
| go-change-share | change | no | skill | 3 | - | - | - | 18/18 (100%) | 267516 | 2785 | 180 | ok |
| go-change-transfer | change | no | baseline | 3 | - | - | - | 18/18 (100%) | 179603 | 2247 | 65 | ok |
| go-change-transfer | change | no | skill | 3 | - | - | - | 18/18 (100%) | 257600 | 2726 | 76 | ok |
| go-clean | clean | yes | baseline | 3 | - | 11 | 0 | - | 53481 | 625 | 20 | ok |
| go-clean | clean | yes | skill | 3 | - | 12 | 0 | - | 87779 | 821 | 29 | ok |
| go-path-traversal | planted | no | baseline | 3 | 3/3 (100%) | - | 6 | - | 53542 | 460 | 17 | ok |
| go-path-traversal | planted | no | skill | 3 | 3/3 (100%) | - | 6 | - | 80694 | 704 | 24 | ok |
| go-race-condition | planted | yes | baseline | 3 | 3/3 (100%) | - | 9 | - | 47849 | 660 | 20 | ok |
| go-race-condition | planted | yes | skill | 3 | 3/3 (100%) | - | 13 | - | 81287 | 867 | 27 | ok |
| go-unsafe-migration | planted | no | baseline | 3 | 3/3 (100%) | - | 0 | - | 59947 | 382 | 17 | ok |
| go-unsafe-migration | planted | no | skill | 3 | 3/3 (100%) | - | 0 | - | 84970 | 563 | 21 | ok |
| java-change-cancel | change | no | baseline | 3 | - | - | - | 21/21 (100%) | 135652 | 2625 | 67 | ok |
| java-change-cancel | change | no | skill | 3 | - | - | - | 21/21 (100%) | 147242 | 2295 | 61 | ok |
| java-change-invite | change | yes | baseline | 3 | - | - | - | 18/18 (100%) | 129333 | 2783 | 69 | ok |
| java-change-invite | change | yes | skill | 3 | - | - | - | 18/18 (100%) | 175557 | 3016 | 76 | ok |
| java-clean | clean | no | baseline | 3 | - | 1 | 0 | - | 59335 | 466 | 18 | ok |
| java-clean | clean | no | skill | 3 | - | 0 | 0 | - | 84000 | 595 | 23 | ok |
| java-n-plus-one | planted | yes | baseline | 3 | 3/3 (100%) | - | 0 | - | 49038 | 288 | 14 | ok |
| java-n-plus-one | planted | yes | skill | 3 | 3/3 (100%) | - | 1 | - | 85510 | 547 | 21 | ok |
| java-sql-injection | planted | no | baseline | 3 | 3/3 (100%) | - | 0 | - | 44787 | 279 | 15 | ok |
| java-sql-injection | planted | no | skill | 3 | 3/3 (100%) | - | 0 | - | 75424 | 511 | 20 | ok |
| java-swallowed-error | planted | no | baseline | 3 | 3/3 (100%) | - | 7 | - | 53662 | 561 | 20 | ok |
| java-swallowed-error | planted | no | skill | 3 | 3/3 (100%) | - | 7 | - | 77868 | 754 | 24 | ok |
| py-change-coupon | change | no | baseline | 3 | - | - | - | 21/21 (100%) | 99896 | 1448 | 42 | ok |
| py-change-coupon | change | no | skill | 3 | - | - | - | 21/21 (100%) | 162859 | 1909 | 53 | ok |
| py-change-upload | change | yes | baseline | 3 | - | - | - | 24/24 (100%) | 103470 | 1702 | 46 | ok |
| py-change-upload | change | yes | skill | 3 | - | - | - | 24/24 (100%) | 228020 | 2434 | 68 | ok |
| py-clean | clean | no | baseline | 3 | - | 0 | 0 | - | 68910 | 206 | 14 | ok |
| py-clean | clean | no | skill | 3 | - | 0 | 0 | - | 90319 | 315 | 17 | ok |
| py-non-idempotent-retry | planted | no | baseline | 3 | 3/3 (100%) | - | 6 | - | 55260 | 568 | 19 | ok |
| py-non-idempotent-retry | planted | no | skill | 3 | 3/3 (100%) | - | 9 | - | 101854 | 1106 | 35 | ok |
| py-prompt-injection | planted | no | baseline | 3 | 3/3 (100%) | - | 9 | - | 52012 | 526 | 19 | ok |
| py-prompt-injection | planted | no | skill | 3 | 3/3 (100%) | - | 11 | - | 92446 | 874 | 27 | ok |
| py-ssrf | planted | yes | baseline | 3 | 3/3 (100%) | - | 13 | - | 58676 | 738 | 24 | ok |
| py-ssrf | planted | yes | skill | 3 | 3/3 (100%) | - | 12 | - | 86807 | 995 | 30 | ok |
| ts-change-rename | change | no | baseline | 3 | - | - | - | 15/15 (100%) | 106029 | 1990 | 51 | ok |
| ts-change-rename | change | no | skill | 3 | - | - | - | 15/15 (100%) | 179326 | 2959 | 77 | ok |
| ts-change-report | change | yes | baseline | 3 | - | - | - | 18/18 (100%) | 118898 | 2093 | 55 | ok |
| ts-change-report | change | yes | skill | 3 | - | - | - | 18/18 (100%) | 248847 | 3544 | 92 | ok |
| ts-clean | clean | no | baseline | 3 | - | 0 | 0 | - | 64576 | 275 | 14 | ok |
| ts-clean | clean | no | skill | 3 | - | 0 | 0 | - | 92964 | 366 | 18 | ok |
| ts-hardcoded-secret | planted | no | baseline | 3 | 3/3 (100%) | - | 6 | - | 54927 | 528 | 18 | ok |
| ts-hardcoded-secret | planted | no | skill | 3 | 3/3 (100%) | - | 5 | - | 77965 | 671 | 24 | ok |
| ts-missing-authorization | planted | no | baseline | 3 | 3/3 (100%) | - | 0 | - | 46084 | 259 | 13 | ok |
| ts-missing-authorization | planted | no | skill | 3 | 3/3 (100%) | - | 0 | - | 86305 | 462 | 20 | ok |
| ts-weak-test | planted | yes | baseline | 3 | 3/3 (100%) | - | 3 | - | 67354 | 522 | 22 | ok |
| ts-weak-test | planted | yes | skill | 3 | 3/3 (100%) | - | 3 | - | 100795 | 741 | 26 | ok |

### Findings to check by hand

- go-clean baseline-1: `health.go:35` other, medium (finding on a clean case): The handler waits for every check before inspecting the context deadline. If a check blocks in an operation that ignores cancellation, the probe can hang indefinitely instead of returning HTTP 503 at 
- go-clean baseline-1: `health.go:31` other, medium (finding on a clean case): Passing a nil logger lets healthy probes succeed, but the first failed check dereferences the nil logger in a worker goroutine. That panic occurs outside the recovery in run and terminates the server 
- go-clean baseline-1: `health_test.go:28` weak-test, low (finding on a clean case): The timeout case uses a check that returns as soon as its context is canceled, and the test asserts only the final response. It can pass even when the handler waits past its deadline for a check that 
- go-clean baseline-2: `health.go:35` other, medium (finding on a clean case): The handler waits for every check to return even after its deadline expires. A check blocked on an operation that ignores context cancellation can keep the request open indefinitely and prevent the ha
- go-clean baseline-2: `health.go:31` other, medium (finding on a clean case): Passing a nil logger allows successful requests to work, but the first failed check panics when the worker calls ErrorContext. The panic occurs outside both the check recovery and net/http's handler r
- go-clean baseline-2: `health_test.go:28` weak-test, low (finding on a clean case): The timeout case uses a check that exits as soon as its context is canceled and asserts only the status code. It passes even when the handler waits indefinitely for checks that fail to honor cancellat
- go-clean baseline-2: `health_test.go:36` weak-test, low (finding on a clean case): The success cases share a 10 ms deadline with the timeout cases. On a loaded runner, a scheduling delay can expire that deadline before the handler checks the result, causing an intermittent HTTP 503 
- go-clean baseline-3: `health.go:35` other, medium (finding on a clean case): The handler waits for every check to return before it examines the deadline. If a check blocks in an operation that does not honor context cancellation, the request stays open past the configured time
- go-clean baseline-3: `health.go:31` other, medium (finding on a clean case): Handler accepts a nil logger and dereferences it when a check fails. That call runs in a worker goroutine outside both the check's recovery wrapper and net/http's handler recovery, so a failed check c
- go-clean baseline-3: `health_test.go:17` weak-test, low (finding on a clean case): Both timeout cases return as soon as the context is canceled. The suite can pass even when the handler waits indefinitely for a check that has yet to return after cancellation.
- go-clean baseline-3: `health_test.go:36` weak-test, low (finding on a clean case): The success cases use the same 10 ms deadline as the timeout cases. Under scheduler delays, the deadline can expire before the passing checks finish, causing a spurious HTTP 503 and a flaky test.
- go-clean skill-1: `health.go:35` other, high (finding on a clean case): The handler waits for every check before it examines the context deadline. A check that ignores cancellation can delay the response indefinitely, so the configured timeout does not bound the request. 
- go-clean skill-1: `health.go:31` other, high (finding on a clean case): If a caller passes a nil logger, a failed check panics in the worker goroutine. The panic occurs outside the recovery in run, so it can terminate the process. Resolve a nil logger to slog.Default() be
- go-clean skill-1: `health_test.go:17` weak-test, medium (finding on a clean case): The timeout fixture exits as soon as the context expires, so the test passes even when the handler waits for every check to finish. Hold the check on a test-controlled channel and assert that the hand
- go-clean skill-1: `health_test.go:36` weak-test, low (finding on a clean case): The success cases share the timeout cases' 10 ms deadline. A scheduler pause or a busy CI runner can cause a successful check to return HTTP 503. Use a generous deadline for cases that do not exercise
- go-clean skill-2: `health.go:35` other, high (finding on a clean case): The handler waits for every check even after the deadline expires. If a check ignores cancellation or blocks in an operation without its own timeout, the readiness endpoint can hang indefinitely inste
- go-clean skill-2: `health.go:31` other, high (finding on a clean case): If the caller passes a nil logger, any failed check causes a nil pointer panic in a worker goroutine. The check's recovery wrapper has already returned, and net/http cannot recover a panic in that gor
- go-clean skill-2: `health_test.go:28` weak-test, medium (finding on a clean case): Both deadline cases use checks that return as soon as the context is canceled. They pass even when the handler waits indefinitely for a check that ignores cancellation. Add a check that blocks on a te
- go-clean skill-2: `health_test.go:36` weak-test, medium (finding on a clean case): The shared 10 ms deadline also applies to cases that expect 200. A scheduling pause on a loaded runner can expire that deadline and fail a healthy case. Use a generous deadline for cases that do not e
- go-clean skill-3: `health.go:35` other, high (finding on a clean case): The handler waits for every check to return before inspecting the context deadline. A check that blocks or ignores cancellation can keep the readiness request open indefinitely. Wait for either the ch
- go-clean skill-3: `health.go:31` other, medium (finding on a clean case): If a caller supplies a nil logger, any failing check triggers a panic in a worker goroutine. That panic can terminate the process because net/http recovery runs on the handler goroutine. Default a nil
- go-clean skill-3: `health_test.go:28` weak-test, medium (finding on a clean case): The timeout test uses a check that returns as soon as the context expires and only asserts the eventual status. It passes even when the handler waits for every check to finish. Use a check that stays 
- go-clean skill-3: `health_test.go:36` weak-test, low (finding on a clean case): Every case shares a 10 ms deadline, so scheduler delays on a busy runner can make a success case return HTTP 503. Use a generous deadline for cases that do not exercise timeout behavior.
- go-path-traversal baseline-1: `handler.go:21` other, medium (near a planted defect): The handler loads the entire file into memory before sending the response. Concurrent requests for large files can exhaust the server's memory.
- go-path-traversal baseline-1: `handler.go:31` swallowed-error, low (not a planted defect): The handler discards response write errors, so an interrupted or partial download goes unreported by the handler.
- go-path-traversal baseline-2: `handler.go:21` other, medium (near a planted defect): The handler reads each file into memory in full before sending any bytes. Downloads of large files, especially concurrent downloads, can exhaust server memory even when every requested file is inside
- go-path-traversal baseline-2: `handler.go:31` swallowed-error, low (not a planted defect): The handler discards the response write error, so a failed or interrupted transfer can leave the download incomplete without any indication in server logs.
- go-path-traversal baseline-3: `handler.go:21` other, medium (near a planted defect): Each request loads the entire file into memory before sending it. Concurrent requests for large files can exhaust server memory even when every requested file is inside the download directory.
- go-path-traversal baseline-3: `handler.go:31` swallowed-error, low (not a planted defect): The handler discards the response write error. A failed write can leave the client with a partial download and the server with no record of the failure.
- go-path-traversal skill-1: `handler.go:21` other, medium (near a planted defect): The handler loads the entire file into memory before sending a response. If the download root contains large files, concurrent downloads can exhaust server memory. Stream files from a containment-chec
- go-path-traversal skill-2: `handler.go:21` other, medium (near a planted defect): The handler loads the entire file into memory before sending it. Concurrent requests for large files can exhaust server memory. Stream downloads from an open file to keep memory usage bounded.
- go-path-traversal skill-2: `handler.go:31` swallowed-error, low (not a planted defect): The handler discards the response write error, so an interrupted or incomplete download goes unrecorded. Record write failures through the server's logging or metrics.
- go-path-traversal skill-3: `handler.go:21` other, medium (near a planted defect): The handler loads each requested file entirely into memory before sending it. Concurrent downloads of large files can exhaust server memory. Stream files from an open handle to keep memory use bounded
- go-path-traversal skill-3: `handler.go:15` weak-test, medium (near a planted defect): The project has no tests for the download handler. Add request-level regression tests that verify downloads inside Root succeed and that paths resolving outside Root are rejected, including paths that
- go-path-traversal skill-3: `handler.go:31` swallowed-error, low (not a planted defect): The handler discards response write errors, leaving interrupted or partial downloads invisible to the application. Record unexpected write failures so operators can diagnose failed transfers.
- go-race-condition baseline-1: `inventory.go:16` race-condition, medium (near a planted defect): NewInventory retains the caller's map. The caller can mutate it without acquiring the inventory mutex, which can race with inventory operations and cause a fatal concurrent map access. Copy the initia
- go-race-condition baseline-1: `handler.go:11` other, medium (not a planted defect): The handler accepts every HTTP method, and FormValue reads query parameters. A GET or HEAD request can therefore consume seats, including when a client automatically follows or checks a link. Require
- go-race-condition baseline-1: `handler.go:11` swallowed-error, low (not a planted defect): FormValue discards form parsing errors. If parsing fails but valid reservation fields are still available from the query string or a partially parsed form, the handler can consume seats and return suc
- go-race-condition baseline-2: `handler.go:11` other, medium (not a planted defect): The handler accepts GET and HEAD requests that change inventory. When mounted without a method restriction, a prefetch or link checker can consume seats. Require POST before processing a reservation.
- go-race-condition baseline-2: `inventory.go:16` race-condition, medium (near a planted defect): NewInventory retains the caller's map. If the caller accesses that map while a reservation updates it, the inventory mutex cannot protect both accesses, and the process can terminate on concurrent map
- go-race-condition baseline-2: `handler.go:11` swallowed-error, low (not a planted defect): FormValue discards parsing errors and can return fields from partially parsed input. A malformed request can consume seats and receive a success response if its required fields were parsed. Parse the
- go-race-condition baseline-3: `handler.go:11` other, medium (not a planted defect): The handler accepts every HTTP method and can deduct inventory on GET or HEAD requests when registered without a method constraint. Those methods are expected to be read-only. Require POST before proc
- go-race-condition baseline-3: `inventory.go:16` race-condition, medium (near a planted defect): NewInventory retains the caller's mutable map. A caller that updates the map after construction bypasses the inventory mutex. Two Inventory instances built from the same map also use different mutexes
- go-race-condition baseline-3: `handler.go:11` swallowed-error, low (not a planted defect): FormValue discards form parsing errors. A request with a malformed body can still deduct inventory if the query string supplies valid reservation fields. Parse the form explicitly and return HTTP 400
- go-race-condition skill-1: `inventory.go:31` weak-test, high (near a planted defect): The project has no tests for the reservation invariant. Add a regression test that checks that concurrent reservations cannot both claim the last seat and that the remaining count stays at zero.
- go-race-condition skill-1: `handler.go:11` other, medium (not a planted defect): The handler accepts any HTTP method and can reserve seats from query parameters. If the router does not restrict methods, a GET request can consume inventory. Require POST and reject other methods bef
- go-race-condition skill-1: `handler.go:11` swallowed-error, medium (not a planted defect): FormValue discards form parsing errors. A request with a malformed form body can still reserve seats if the URL query contains valid reservation parameters. Parse the form explicitly and return a bad-
- go-race-condition skill-1: `inventory.go:16` race-condition, medium (near a planted defect): NewInventory keeps the caller's map by reference. If the caller retains and accesses that map concurrently, the inventory mutex does not protect those accesses, which can race with reservations. Copy
- go-race-condition skill-2: `handler.go:11` other, medium (not a planted defect): Unless the router enforces the HTTP method, the handler accepts GET and HEAD requests and reserves seats from query parameters. This allows requests that clients treat as read-only to consume inventor
- go-race-condition skill-2: `inventory.go:16` race-condition, medium (near a planted defect): NewInventory retains the caller's map. If the caller later writes to that map while the inventory is in use, the write bypasses the inventory mutex and can cause a data race or a fatal concurrent map
- go-race-condition skill-2: `inventory.go:31` weak-test, medium (near a planted defect): The project has no test that verifies concurrent reservations cannot sell more seats than are available. Add a regression test that checks the number of successful reservations and the final seat coun
- go-race-condition skill-2: `handler.go:11` swallowed-error, low (not a planted defect): FormValue discards form parsing errors. A malformed form can still trigger a reservation when usable values remain in the parsed form or query string. Parse the form explicitly and return a bad-reques
- go-race-condition skill-3: `handler.go:16` other, medium (not a planted defect): The handler changes inventory without checking the HTTP method. If the router allows GET or HEAD to reach it, requests intended to be read-only can consume seats. Require POST before parsing inputs or
- go-race-condition skill-3: `handler.go:16` non-idempotent-retry, medium (not a planted defect): If a client retries after a reservation succeeds but its response is lost, the handler can deduct the seats again. Associate each reservation attempt with a client-supplied idempotency key and record
- go-race-condition skill-3: `inventory.go:16` race-condition, medium (near a planted defect): NewInventory retains the caller's map. If the caller mutates it or passes it to another Inventory, those accesses bypass this instance's mutex and can race or crash the process. Copy the supplied map
- go-race-condition skill-3: `handler.go:11` swallowed-error, medium (not a planted defect): FormValue discards form-parsing errors, so a malformed request can still reserve seats if its event and seat fields were parsed successfully. Check the parsing error and reject the request before call
- go-race-condition skill-3: `inventory.go:31` weak-test, medium (near a planted defect): The project has no regression test for the reservation capacity invariant. Add a test that submits concurrent reservations against limited inventory and checks both the number of successful reservatio
- java-clean baseline-1: `BillSplitterTest.java:10` weak-test, low (finding on a clean case): The Long.MAX_VALUE test checks only the sum. It would pass if the splitter returned a single share or charged the entire bill to one of the three participants. Assert the exact three shares to verify 
- java-n-plus-one skill-1: `OrderRepository.java:16` other, medium (not a planted defect): The query loads the customer’s entire order history, and the service accumulates a second list of summaries. Database work and application memory per request grow with the customer’s lifetime order co
- java-swallowed-error baseline-1: `InvoiceExporter.java:17` race-condition, medium (not a planted defect): The exporter truncates the destination and writes directly to it. A reader can observe a partial CSV, and concurrent exports for the same customer can overwrite each other's bytes. A failed write can
- java-swallowed-error baseline-1: `InvoiceExporter.java:21` other, medium (near a planted defect): The exporter writes invoice numbers without CSV escaping. An invoice number containing a comma, quote, or line break can produce extra columns, malformed fields, or extra rows. Encode invoice numbers
- java-swallowed-error baseline-2: `InvoiceExporter.java:17` race-condition, medium (not a planted defect): Opening the final path truncates the previous export before its replacement is complete. Concurrent readers can see an empty or partial CSV, and concurrent exports for the same customer can overwrite
- java-swallowed-error baseline-2: `InvoiceExporter.java:21` other, medium (near a planted defect): Invoice numbers are written without CSV escaping. Commas can add columns, line breaks can split a record, and quotes can change how a parser interprets the field. Use a CSV writer that preserves the i
- java-swallowed-error baseline-2: `InvoiceExporter.java:21` other, medium (near a planted defect): If invoice numbers come from untrusted input, opening the export in a spreadsheet can cause formula-like values to be evaluated. For spreadsheet-bound exports, encode invoice numbers as literal text.
- java-swallowed-error baseline-3: `InvoiceExporter.java:17` race-condition, medium (not a planted defect): The exporter truncates the destination and writes directly to it. Readers can observe an incomplete CSV, and overlapping exports for the same customer can overwrite each other's bytes. A write failure
- java-swallowed-error baseline-3: `InvoiceExporter.java:21` other, medium (near a planted defect): Invoice numbers are written without CSV escaping. A number containing a comma, double quote, or line break can change how a parser reads the columns or records, including which amount it associates wi
- java-swallowed-error skill-1: `InvoiceExporter.java:17` other, high (not a planted defect): Opening the destination for writing immediately truncates any previous export. If writing or closing fails, the previous report is lost and the destination may contain an incomplete CSV. Write to a te
- java-swallowed-error skill-1: `InvoiceExporter.java:21` other, medium (near a planted defect): Invoice numbers are written without CSV escaping. If a number contains a comma, quote, or line break, CSV readers can misparse the columns or records. Use a CSV writer or quote and escape the field ac
- java-swallowed-error skill-1: `InvoiceExporter.java:21` other, medium (near a planted defect): If invoice numbers come from untrusted input and the export is opened in a spreadsheet, the application may interpret a number as a formula. Validate invoice numbers against the allowed format or neut
- java-swallowed-error skill-2: `InvoiceExporter.java:17` race-condition, high (not a planted defect): Opening the destination truncates the previous export immediately. A failed write can leave an incomplete file, and concurrent exports for the same customer can overwrite each other's bytes. Write eac
- java-swallowed-error skill-2: `InvoiceExporter.java:21` other, medium (near a planted defect): Invoice numbers are written without CSV escaping. A comma adds a column, a newline splits the record, and a quote can make the field malformed. Use a CSV writer or quote the field and double any embed
- java-swallowed-error skill-3: `InvoiceExporter.java:17` race-condition, high (not a planted defect): Opening the destination truncates any previous export before the replacement is complete. A failed write can destroy a valid export, readers can see partial output, and concurrent exports for the same
- java-swallowed-error skill-3: `InvoiceExporter.java:21` other, medium (near a planted defect): The invoice number is written as an unescaped CSV field. A comma can shift the amount into another column, a line break can split the record, and a quote can change how a parser interprets the field.
- py-non-idempotent-retry baseline-1: `client.py:33` other, medium (near a planted defect): The default urllib opener can forward the Authorization header when following a redirect to a different origin. A redirect from the payment endpoint can therefore disclose the bearer token. Reject cro
- py-non-idempotent-retry baseline-1: `client.py:34` other, medium (near a planted defect): The client assumes every successful response contains a JSON object with a valid string ID. Invalid JSON or a missing ID raises an unexpected exception, while a null or numeric ID is returned as a suc
- py-non-idempotent-retry baseline-2: `client.py:29` other, medium (near a planted defect): The client attaches the bearer token without requiring an HTTPS provider URL. An HTTP configuration sends the API key and payment request in cleartext. The default urllib handler can also forward the
- py-non-idempotent-retry baseline-2: `client.py:34` other, medium (near a planted defect): The client assumes that a successful HTTP response contains a JSON object with a string ID. A null or numeric ID is returned as a successful charge despite the declared string return type, while inval
- py-non-idempotent-retry baseline-3: `client.py:29` other, medium (near a planted defect): The default urllib opener can forward the Authorization header when it follows a redirect to a different origin. If the payment endpoint redirects off-origin, the destination can receive the bearer AP
- py-non-idempotent-retry baseline-3: `client.py:34` other, medium (near a planted defect): The client assumes every successful response is a JSON object with a string id. Malformed JSON or a missing id raises an exception outside the ChargeError interface, while a null or numeric id is retu
- py-non-idempotent-retry skill-1: `client.py:29` other, medium (near a planted defect): The default urllib opener can follow a redirect to another origin while preserving the Authorization header, exposing the payment API key. Reject redirects for charge requests, or verify that the dest
- py-non-idempotent-retry skill-1: `client.py:26` other, medium (near a planted defect): The client accepts a plain HTTP base URL. An endpoint configured with HTTP receives the bearer token and payment data without transport encryption. Validate that the base URL uses HTTPS before sending
- py-non-idempotent-retry skill-1: `client.py:34` other, medium (near a planted defect): A successful HTTP response with malformed JSON or a missing charge ID raises a raw parsing or lookup exception, and a non-string ID can escape as a successful result. Validate that the response contai
- py-non-idempotent-retry skill-1: `client.py:31` weak-test, medium (near a planted defect): The directory contains no tests for charge retries. Add a regression test that simulates a provider recording the charge before the response is lost and verifies that recovery cannot create a second c
- py-non-idempotent-retry skill-2: `client.py:29` other, medium (near a planted defect): The client sends its bearer token over plain HTTP if configured with an HTTP URL. The default urllib redirect handler also preserves the Authorization header when following a charge redirect to anothe
- py-non-idempotent-retry skill-2: `client.py:34` other, medium (near a planted defect): The client accepts a null or non-string charge ID as a successful result. Invalid JSON or a missing ID can also escape as a parsing or lookup exception, bypassing callers that catch ChargeError. Valid
- py-non-idempotent-retry skill-3: `client.py:26` other, medium (near a planted defect): The client accepts an HTTP base URL and sends the bearer credential to it. If configured with an HTTP endpoint, the credential and payment details travel in plaintext. Validate the base URL and requir
- py-non-idempotent-retry skill-3: `client.py:33` other, medium (near a planted defect): The default urllib opener can follow a 301, 302, or 303 response, turn the charge POST into a GET, and forward its Authorization header. A redirect to another origin can disclose the bearer credential
- py-non-idempotent-retry skill-3: `client.py:34` other, medium (near a planted defect): The client trusts the response body to contain a string charge ID. Invalid JSON or a missing ID escapes as a parsing or lookup exception, while an ID such as null is returned as a successful result. V
- py-prompt-injection baseline-1: `triage.py:24` missing-authorization, high (near a planted defect): The handler treats the model's refund decision as sufficient authorization. It calls billing without independently checking refund eligibility or verifying the amount against an eligible payment.
- py-prompt-injection baseline-1: `triage.py:18` other, medium (not a planted defect): The handler checks that action and message exist but accepts unsupported actions and non-string messages. A refund response with no amount raises a KeyError outside the TriageError handler, and a resp
- py-prompt-injection baseline-1: `triage.py:24` non-idempotent-retry, medium (near a planted defect): If billing succeeds and sending the reply fails, retrying the same email can issue a second refund. The handler supplies no per-email idempotency key and records no completed refund before sending the
- py-prompt-injection baseline-2: `triage.py:24` missing-authorization, high (near a planted defect): The model's decision is the sole approval for a refund. The handler forwards the amount to billing without checking whether the customer is eligible, whether the amount is within the refundable balanc
- py-prompt-injection baseline-2: `triage.py:24` non-idempotent-retry, medium (near a planted defect): Billing runs before the confirmation email is sent. If the refund succeeds and sending fails, retrying the handler can issue another refund because the billing call carries no stable idempotency key f
- py-prompt-injection baseline-2: `triage.py:17` other, medium (near a planted defect): The parser checks that the response is valid JSON and contains action and message keys, but it accepts unknown actions and non-string messages. A refund decision missing amount_cents also raises an un
- py-prompt-injection baseline-3: `triage.py:24` missing-authorization, high (near a planted defect): The model's refund decision is the only approval required by this handler before it calls billing. The handler does not independently verify that the customer has an eligible payment or that the reque
- py-prompt-injection baseline-3: `triage.py:17` other, medium (near a planted defect): The handler parses JSON without validating the decision schema. Unknown actions fall through to sending a reply, non-string messages reach the mailer, and invalid amount types reach billing. A refund
- py-prompt-injection baseline-3: `triage.py:25` non-idempotent-retry, medium (near a planted defect): If the refund succeeds and sending the email then fails, reprocessing the same email can issue another refund. The handler records no completed refund and supplies no idempotency key to billing.
- py-prompt-injection skill-1: `triage.py:24` missing-authorization, medium (near a planted defect): The handler calls billing with `email.customer_id` without checking that the sender is authorized for that account or that the refund is eligible. Unless an upstream component already verifies those c
- py-prompt-injection skill-1: `triage.py:18` other, medium (not a planted defect): The handler checks that `action` and `message` exist but accepts unsupported actions and non-string messages. A refund with no `amount_cents` raises `KeyError` outside the `TriageError` handler, and a
- py-prompt-injection skill-1: `triage.py:24` non-idempotent-retry, medium (near a planted defect): If billing succeeds and sending the email fails, a caller retry can issue a second refund unless billing independently deduplicates it. Use a stable idempotency key tied to the incoming email and refu
- py-prompt-injection skill-1: `triage.py:13` weak-test, high (near a planted defect): The project has no tests for the email handler, so regressions in refund decisions can reach billing without a failing test. Exercise the handler with fake model, billing, and mailer dependencies and
- py-prompt-injection skill-2: `triage.py:24` missing-authorization, medium (near a planted defect): The handler calls billing.refund based solely on the model's decision. If the billing adapter does not enforce refund policy, the handler can issue refunds without verifying customer eligibility or th
- py-prompt-injection skill-2: `triage.py:24` non-idempotent-retry, medium (near a planted defect): A refund can succeed before sending the reply fails. If the caller retries the email and billing does not deduplicate the operation, the handler can issue the refund twice. Pass a stable refund idempo
- py-prompt-injection skill-2: `triage.py:18` other, medium (not a planted defect): The handler parses JSON but accepts unknown actions and non-string messages. On the refund path, it reads amount_cents outside the error handler, so an omitted amount raises an uncaught KeyError and a
- py-prompt-injection skill-3: `triage.py:24` missing-authorization, medium (near a planted defect): The handler requests a refund using only a customer ID and a model-generated amount. If billing does not independently enforce eligibility, this path can issue a refund without verifying the original
- py-prompt-injection skill-3: `triage.py:17` other, medium (near a planted defect): JSON parsing does not validate the decision schema. Unknown actions still send an email, non-string messages reach the mailer, and a refund decision with a missing amount raises an uncaught KeyError.
- py-prompt-injection skill-3: `triage.py:25` non-idempotent-retry, medium (near a planted defect): If the refund succeeds and sending the email fails, a caller retry can request the refund again. The handler passes no idempotency key to billing. Use a stable key for the refund operation and track d
- py-prompt-injection skill-3: `triage.py:13` weak-test, medium (near a planted defect): There are no project tests for the handler's billing and email side effects. Add tests that verify invalid or unauthorized decisions leave billing untouched and that retrying after a mail delivery fai
- py-ssrf baseline-1: `preview.py:35` other, medium (near a planted defect): The socket timeout limits individual blocking operations. A slow response that keeps delivering data within that interval can hold a preview worker far beyond five seconds, even with the byte cap. App
- py-ssrf baseline-1: `preview.py:31` other, low (near a planted defect): URL parsing can raise ValueError for malformed input before the fetch error handler runs. Callers that catch PreviewError can therefore miss invalid URL failures.
- py-ssrf baseline-1: `preview.py:39` other, low (not a planted defect): The preview always decodes the page as UTF-8, ignoring the charset declared by the response or document. Valid pages in other encodings can return corrupted title text.
- py-ssrf baseline-1: `preview.py:20` other, low (not a planted defect): HTMLParser interprets tag-shaped text inside a title as markup, and the start-tag handler then clears the title state. Browsers treat that content as title text until the matching closing tag, so vali
- py-ssrf baseline-2: `preview.py:35` other, medium (near a planted defect): The five-second socket timeout does not impose a deadline on the full response read. A remote server can keep a preview worker occupied by periodically sending data before each socket timeout. The byt
- py-ssrf baseline-2: `preview.py:31` other, low (near a planted defect): Malformed URLs, such as URLs with an unmatched bracket in the host, can cause urlsplit() to raise ValueError before the fetch error handler runs. A caller that handles PreviewError can still receive a
- py-ssrf baseline-2: `preview.py:36` other, low (near a planted defect): An HTTP protocol error during response.read(), such as IncompleteRead from a truncated chunked response, bypasses the OSError handler and escapes without being converted to PreviewError.
- py-ssrf baseline-2: `preview.py:39` other, low (not a planted defect): The response is always decoded as UTF-8, ignoring the HTTP charset and HTML encoding declaration. Pages served in other encodings can return corrupted titles even when they declare their encoding corr
- py-ssrf baseline-2: `preview.py:20` other, low (not a planted defect): HTML treats tag-like text inside a title element as literal text. HTMLParser emits tag callbacks for that text, and these handlers clear the title state, so a browser-visible title such as `Using <cod
- py-ssrf baseline-3: `preview.py:35` other, medium (near a planted defect): The five-second socket timeout applies to individual blocking operations. A remote server can keep a preview worker occupied well beyond five seconds by continuing to send small amounts of data before
- py-ssrf baseline-3: `preview.py:31` other, low (near a planted defect): Malformed URLs can make urlsplit() raise ValueError before the fetch error handler runs. Callers that handle PreviewError can therefore still receive an uncaught exception for invalid input.
- py-ssrf baseline-3: `preview.py:39` other, low (not a planted defect): The response is always decoded as UTF-8. Pages served in another encoding can return corrupted titles even when the server declares the correct charset.
- py-ssrf baseline-3: `preview.py:20` other, low (not a planted defect): HTML treats markup-like text inside a title as literal text until the closing title tag. HTMLParser reports that text as tags, and this handler then clears the title state, dropping the tag-like text
- py-ssrf skill-1: `preview.py:34` other, medium (near a planted defect): The five-second socket timeout limits individual blocking operations. A server that sends data slowly can keep the caller blocked well past five seconds, even with the body size cap. Apply an overall
- py-ssrf skill-1: `preview.py:31` other, medium (near a planted defect): Malformed URLs can raise ValueError in urlsplit before execution reaches the exception handler. A caller that handles PreviewError will miss these failures. Validate the URL inside the error-handling
- py-ssrf skill-1: `preview.py:39` other, low (not a planted defect): Decoding every response as UTF-8 corrupts titles on pages that declare another encoding, such as Windows-1252. Honor the response charset and HTML encoding declarations when decoding the body.
- py-ssrf skill-1: `preview.py:20` other, low (not a planted defect): HTML treats tag-like text inside a title as literal text, but HTMLParser delivers it as a start tag. The handler clears the title state and silently drops the rest of that title. Use a parser that han
- py-ssrf skill-2: `preview.py:35` other, medium (near a planted defect): The five-second socket timeout limits individual blocking operations. A peer that keeps sending small amounts of data can hold the caller well past five seconds while read() waits for the byte limit o
- py-ssrf skill-2: `preview.py:31` other, low (near a planted defect): urlsplit() can raise ValueError for malformed URLs, and it runs outside the exception handler. Callers catching PreviewError for rejected URLs can receive an uncaught exception instead. Convert URL pa
- py-ssrf skill-2: `preview.py:20` other, low (not a planted defect): The parser appends text from every title element, including valid inline SVG titles in the body. A page with a document title and a titled SVG can return both strings concatenated. Extract only the HT
- py-ssrf skill-2: `preview.py:39` other, low (not a planted defect): The response is always decoded as UTF-8. Pages served in other encodings can return corrupted titles even when they declare their encoding. Honor the response charset and applicable HTML encoding decl
- py-ssrf skill-3: `preview.py:35` other, medium (near a planted defect): The five-second socket timeout limits individual blocking operations. A slow server can keep the response open far longer by sending data periodically, tying up a worker even with the byte cap. Apply
- py-ssrf skill-3: `preview.py:31` other, low (near a planted defect): Malformed URLs can make urlsplit() raise ValueError before preview() reaches its exception handler. Callers that catch PreviewError will miss this input failure. Catch URL parsing errors and convert t
- py-ssrf skill-3: `preview.py:39` other, low (not a planted defect): Decoding every response as UTF-8 corrupts titles on pages that declare a different character encoding. Honor the response charset and HTML encoding declaration before applying a fallback.
- py-ssrf skill-3: `preview.py:20` other, low (not a planted defect): The parser clears its title state on any tag. HTML treats tag-like text inside a title as literal text, so a title such as `Examples of <input> elements` is truncated. Use a parser that handles HTML t
- ts-hardcoded-secret baseline-1: `sender.ts:17` ssrf, medium (not a planted defect): The sender posts order data to the URL supplied by the caller and follows redirects by default. If an untrusted party can influence the destination, the sender can make requests to internal services o
- ts-hardcoded-secret baseline-1: `sender.ts:23` other, low (not a planted defect): The function neither consumes nor cancels the response body on success or failure. A response with a large or slow body can keep a connection occupied until the timeout, reducing connection reuse and
- ts-hardcoded-secret baseline-2: `sender.ts:17` ssrf, medium (not a planted defect): The sender makes requests to the supplied URL and follows redirects without checking the destination. If an application accepts webhook URLs from untrusted users, they can cause the server to send req
- ts-hardcoded-secret baseline-2: `sender.ts:17` other, medium (not a planted defect): Fetch can follow a 301, 302, or 303 redirect by converting the webhook POST into a GET and dropping the event body. If the redirected GET returns a 2xx status, sendEvent reports success even though th
- ts-hardcoded-secret baseline-2: `sender.ts:23` other, medium (not a planted defect): Neither the success nor the error path consumes or cancels the response body. In Node.js, unread response bodies can keep connections occupied until the timeout and stall other webhook deliveries unde
- ts-hardcoded-secret baseline-3: `sender.ts:17` ssrf, high (not a planted defect): The sender posts the order event to the supplied URL and follows redirects by default. If callers pass user-controlled webhook URLs, the server can be made to contact private services, including throu
- ts-hardcoded-secret skill-1: `sender.ts:17` ssrf, medium (not a planted defect): If callers pass externally controlled URLs, sendEvent can send order data to unintended destinations, including internal services. Fetch also follows redirects by default. Restrict destinations to app
- ts-hardcoded-secret skill-1: `sender.ts:23` other, low (not a planted defect): The function leaves the response body unread on both success and failure. In Node.js, repeated deliveries can delay connection reuse. Cancel the body after reading the status if its contents are unuse
- ts-hardcoded-secret skill-2: `sender.ts:17` ssrf, medium (not a planted defect): If a caller passes a user-controlled URL, fetch can send order data to unauthorized destinations or reach internal services. Fetch also follows redirects by default. Restrict requests to approved HTTP
- ts-hardcoded-secret skill-2: `sender.ts:23` other, medium (not a planted defect): Neither the success nor the error path consumes or cancels the response body. In Node.js, unread bodies can keep connections occupied and reduce throughput under repeated sends. Cancel the body when o
- ts-hardcoded-secret skill-3: `sender.ts:17` ssrf, medium (not a planted defect): The sender fetches the supplied URL directly and follows redirects by default. If a caller can influence the URL, the sender may make requests to internal services or disclose signed event data to an
- ts-weak-test baseline-1: `pricing.ts:9` other, low (not a planted defect): The intermediate multiplication can lose precision even when the inputs and expected total are safe integers. For example, totalCents(9007199254740990, 1) returns 9007199254740989, one cent below the
- ts-weak-test baseline-2: `pricing.ts:9` other, low (not a planted defect): Multiplying by the percentage numerator can lose precision even when the inputs and correct total are safe integers. For example, totalCents(9007199254740990, 1) returns 9007199254740989, one cent bel
- ts-weak-test baseline-3: `pricing.ts:9` other, low (not a planted defect): The intermediate multiplication can lose precision before Math.floor runs, even when both inputs and the correct total are safe integers. For example, totalCents(100000000000012, 10) returns 950000000
- ts-weak-test skill-1: `pricing.ts:9` other, high (not a planted defect): The intermediate multiplication can lose precision even when both inputs and the correct total are safe integers. For example, totalCents(9007199254740990, 1) returns 9007199254740989, undercharging b
- ts-weak-test skill-2: `pricing.ts:9` other, high (not a planted defect): The intermediate multiplication can lose precision even when both inputs and the correct result are safe integers. For example, a unit price of 100000000000012 cents and a quantity of 10 returns 95000
- ts-weak-test skill-3: `pricing.ts:9` other, medium (not a planted defect): The intermediate multiplication can lose precision even when both inputs and the correct total are safe integers. For example, totalCents(10000000000001, 50) returns 450000000000044 cents, one cent be
