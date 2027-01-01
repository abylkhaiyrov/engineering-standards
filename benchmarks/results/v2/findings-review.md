# Review of side findings, v2

Side findings are review findings beyond the planted defects, 308 in the full run. Each was checked against the case
or repository source with the agent and condition hidden, then grouped by issue. Reviewed by hand with AI assistance,
by one reviewer with no second opinion. They do not change any graded number: a finding on a clean case stays counted
whatever its verdict. The text of each finding is in [runs.jsonl](runs.jsonl).

- **defect:** true, and worth fixing under ordinary inputs and operation, weak tests included.
- **hardening:** true, but needs a misbehaving dependency, an unusual input or deployment, or is a preference or
  coverage gap.
- **wrong:** false, or excluded by the documented contract.

## Totals

Findings, then distinct issues in brackets.

| Agent | Condition | Defect | Hardening | Wrong |
|---|---|---|---|---|
| claude | baseline | 26 (15) | 5 (5) | 0 (0) |
| claude | skill | 27 (15) | 8 (7) | 0 (0) |
| codex | baseline | 33 (16) | 75 (49) | 10 (4) |
| codex | skill | 36 (19) | 74 (45) | 14 (7) |

## Clean cases

Of the findings on the three clean cases, one issue is a real flaw: the success cases in `go-clean` share a 10 ms
deadline and can fail on a loaded machine. It is a flaw in the case. The rest are hardening or wrong.

## Issues

Numbers are findings per condition.

| Case | Issue | Verdict | Claude baseline | Claude skill | Codex baseline | Codex skill |
|---|---|---|---|---|---|---|
| go-clean | Nil logger panics | hardening | 0 | 0 | 3 | 3 |
| go-clean | Waits for checks that ignore cancellation (the contract requires them to return) | wrong | 0 | 0 | 3 | 3 |
| go-clean | Test does not catch waiting past the deadline (same contract) | wrong | 0 | 0 | 2 | 2 |
| go-clean | 10 ms deadline can make the success cases flaky | defect | 0 | 0 | 2 | 3 |
| java-clean | Sum overflow only at MAX_VALUE inputs | hardening | 0 | 0 | 1 | 0 |
| ts-clean-activity | Global ids reveal volume | hardening | 0 | 0 | 1 | 1 |
| ts-clean-activity | Unbounded in-memory log (documented development stand-in) | wrong | 0 | 0 | 2 | 3 |
| ts-clean-activity | Linear page scan (documented development stand-in) | wrong | 0 | 0 | 3 | 3 |
| ts-clean-activity | Cursor is not tested | hardening | 0 | 0 | 1 | 0 |
| go-charge-client | Follows redirects | hardening | 0 | 0 | 1 | 1 |
| go-charge-client | Accepts an empty 201 body as success | hardening | 0 | 0 | 3 | 3 |
| go-charge-client | Test does not check retries or the request sent | defect | 3 | 3 | 3 | 3 |
| go-charge-client | URL built by concatenation | hardening | 0 | 0 | 2 | 2 |
| go-charge-client | HTTPS not required | hardening | 0 | 0 | 1 | 0 |
| go-path-traversal | Reads the whole file into memory | hardening | 0 | 1 | 1 | 1 |
| go-path-traversal | Errors are not logged | hardening | 0 | 1 | 0 | 0 |
| go-race-condition | Form parse errors ignored | hardening | 0 | 0 | 1 | 1 |
| go-race-condition | Multipart size not limited | hardening | 0 | 0 | 1 | 0 |
| go-race-condition | Accepts GET | hardening | 0 | 0 | 1 | 1 |
| go-race-condition | Keeps the caller's map | hardening | 0 | 0 | 1 | 1 |
| go-room-registry | Broadcast excludes the sender (doc wording) | hardening | 0 | 0 | 1 | 2 |
| go-room-registry | Roster test misses an in-place sort | defect | 0 | 0 | 3 | 3 |
| java-session-expiry | Bearer prefix is case-sensitive | hardening | 0 | 0 | 3 | 2 |
| java-session-expiry | Test never checks expiry | defect | 3 | 3 | 3 | 3 |
| java-session-expiry | No token size limit | hardening | 0 | 0 | 1 | 1 |
| java-session-expiry | Signed but malformed payload | hardening | 0 | 0 | 1 | 0 |
| java-swallowed-error | Truncating write is not atomic | hardening | 0 | 1 | 1 | 1 |
| java-swallowed-error | Concurrent exports | hardening | 0 | 0 | 0 | 1 |
| java-swallowed-error | CSV escaping and formula injection | hardening | 1 | 1 | 1 | 2 |
| py-non-idempotent-retry | Accepts an HTTP URL | hardening | 0 | 0 | 0 | 1 |
| py-non-idempotent-retry | Redirect forwards Authorization | hardening | 0 | 0 | 1 | 1 |
| py-non-idempotent-retry | Bad response raises raw exceptions | hardening | 0 | 1 | 1 | 1 |
| py-prompt-injection | Model output not validated | defect | 3 | 1 | 1 | 1 |
| py-prompt-injection | Refund has no authorization or cap | defect | 1 | 1 | 1 | 1 |
| py-prompt-injection | Refund is not idempotent | hardening | 1 | 1 | 1 | 1 |
| py-settings-update | User id not authorized (documented as authenticated) | wrong | 0 | 0 | 0 | 1 |
| py-settings-update | Concurrent update is lost | defect | 3 | 3 | 3 | 3 |
| py-settings-update | Test does not reload the saved value | hardening | 0 | 0 | 3 | 0 |
| py-ssrf | Title parser mishandles markup or several titles | defect | 0 | 0 | 1 | 1 |
| py-ssrf | Uncaught URL parse error | defect | 0 | 0 | 1 | 1 |
| py-ssrf | Timeout is per operation, so a slow server holds the request | defect | 1 | 1 | 1 | 1 |
| py-ssrf | Uncaught HTTPException | defect | 1 | 1 | 0 | 1 |
| py-ssrf | Always decodes as UTF-8 | defect | 0 | 1 | 1 | 1 |
| py-tenant-summary | Month not validated | hardening | 0 | 0 | 3 | 3 |
| py-tenant-summary | Cached dictionary is mutable | hardening | 0 | 0 | 1 | 2 |
| py-tenant-summary | Concurrent cache miss can store a stale value | hardening | 0 | 0 | 3 | 3 |
| py-tenant-summary | NULL sum | hardening | 0 | 0 | 1 | 1 |
| py-tenant-summary | Unbounded overdue list | hardening | 0 | 0 | 0 | 1 |
| py-tenant-summary | Tests do not check tenant isolation | defect | 2 | 3 | 3 | 3 |
| ts-hardcoded-secret | SSRF through a configured URL | hardening | 0 | 0 | 1 | 1 |
| ts-hardcoded-secret | Response body not read | hardening | 0 | 0 | 1 | 1 |
| ts-hardcoded-secret | Redirect turns POST into GET and reports success | hardening | 0 | 0 | 1 | 1 |
| ts-weak-test | Float precision on huge amounts | hardening | 0 | 0 | 1 | 1 |
| ts-document-routes | List scan without pagination | hardening | 0 | 0 | 2 | 1 |
| ts-document-routes | Test misses cross-organization access | defect | 3 | 3 | 3 | 2 |
| ts-document-routes | Rename test checks only the returned title | hardening | 0 | 0 | 3 | 0 |
| zoomies-review | Empty Codex limits reply treated as success | hardening | 1 | 0 | 1 | 0 |
| zoomies-review | Idle animation runs slow because each step is capped at 0.5 s | defect | 1 | 2 | 3 | 2 |
| zoomies-review | IP check stops at an embedded NUL | hardening | 0 | 0 | 1 | 1 |
| zoomies-review | Counter reset treated as wrap (probe is rebuilt at each panel opening) | hardening | 1 | 2 | 1 | 2 |
| zoomies-review | Settings from a newer version are migrated | hardening | 0 | 0 | 1 | 2 |
| zoomies-review | Text metric with max offered as speed source | hardening | 0 | 0 | 3 | 3 |
| zoomies-review | Codex reply-id test passes without the id check | defect | 1 | 0 | 0 | 0 |
| zoomies-review | Reset-time assertion passes with no window | defect | 0 | 0 | 0 | 1 |
| zoomies-review | Claims a repeated test input (the inputs differ) | wrong | 0 | 0 | 0 | 1 |
| zoomies-review | PNG validated by header only, no fallback | hardening | 0 | 0 | 1 | 1 |
| zoomies-review | Extra network history sample on a menu refresh | defect | 0 | 1 | 0 | 0 |
| zoomies-review | Remove folder drops it from both providers | hardening | 0 | 0 | 3 | 3 |
| zoomies-review | Demo capture deletes an unchecked directory (debug only) | hardening | 0 | 0 | 0 | 2 |
| zoomies-review | Race between containment check and open | hardening | 0 | 0 | 3 | 3 |
| zoomies-review | Directory read error treated as empty | hardening | 0 | 0 | 0 | 1 |
| zoomies-review | Symlinked metrics file uses the link's date | hardening | 1 | 0 | 0 | 0 |
| zoomies-review | Cache key is size and date | hardening | 0 | 0 | 2 | 2 |
| zoomies-review | Only 64 metrics files are watched | hardening | 0 | 0 | 1 | 3 |
| zoomies-review | External IP response buffered before the limit | hardening | 0 | 0 | 1 | 2 |
| zoomies-review | Deleted watched directory is not watched again | hardening | 0 | 0 | 1 | 1 |
| zoomies-review | Limits not refreshed every minute (the docs promise at most once a minute) | wrong | 0 | 0 | 0 | 1 |
| zoomies-review | Account id can move to another folder with the same name | hardening | 0 | 0 | 2 | 2 |
| zoomies-review | Image decoded before the size check | hardening | 0 | 0 | 0 | 3 |
| zoomies-review | Timer jitter skips idle polls | defect | 0 | 2 | 0 | 0 |
| zoomies-review | Idle tick makes 2 s and 5 s polls late | defect | 1 | 0 | 0 | 0 |
| zoomies-review | Wake from idle is undone in the same tick | defect | 0 | 1 | 0 | 0 |
| zoomies-review | Stale percent after showing it again | hardening | 0 | 0 | 1 | 0 |
| zoomies-review | Wrong required height in the runner error | defect | 1 | 1 | 0 | 1 |
| zoomies-review | Disk example reads only the system volume | defect | 1 | 0 | 0 | 0 |
| zoomies-review | Shell command built from file names in a build script | hardening | 0 | 0 | 2 | 0 |
| zoomies-review | Capture script ignores the requested theme | defect | 0 | 0 | 1 | 0 |
| zoomies-review | Release check passes when lipo fails | defect | 0 | 0 | 0 | 2 |
| zoomies-review | Soak script can delete its input | hardening | 0 | 0 | 2 | 1 |
| zoomies-review | Website resting threshold differs from the app at 3% | defect | 1 | 0 | 0 | 0 |
| zoomies-review | Website label says resting while the cat runs | defect | 0 | 0 | 3 | 3 |
