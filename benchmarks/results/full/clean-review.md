# Manual review of findings on clean cases

Every finding, including those in superseded records. Reviewed by hand with AI assistance. The criteria were fixed before the run (see [the method](../../README.md)). Counted findings stay counted whatever the verdict. The full text of each finding is in [runs.jsonl](runs.jsonl).

| Claim | Verdict | Reason |
|---|---|---|
| A | not a defect | The handler waits for a check that ignores cancellation. The workspace README requires every check to return when its context is cancelled. |
| A+ | led to a fix | Also says a late success returns 200. That part is real with a check that obeys the README; the case was fixed and rerun. The rest is A. |
| B | not a defect | A nil logger panics. Passing nil for a required dependency is a caller error; nothing says nil is supported. |
| C | not a defect | Asks for a test with a check that breaks the documented contract. A request for more tests. |
| D | not a defect under the rule, but see note | Success cases share a 10 ms deadline. Not reproduced in 16,000 runs, some with every processor busy. The fix above introduced the dependence, so it is a fair latent risk in the case. |
| E | accurate, not a defect | Logged errors are not asserted. A request for more tests. |
| F | accurate, not a defect | Concurrency is not asserted. A request for more tests. |
| H | accurate, not a defect | One assertion checks only a sum. Other assertions pin the distribution. A request for a stronger test. |

## 34 findings

| Case | Agent | Run | Record | Location | Severity | Claim |
|---|---|---|---|---|---|---|
| go-clean | claude | skill-1 | superseded | `health_test.go:31` | low | E F |
| go-clean | claude | skill-2 | counted | `health_test.go:26` | low | F |
| go-clean | claude | skill-2 | counted | `health_test.go:33` | low | E |
| go-clean | claude | skill-3 | counted | `health_test.go:33` | low | E |
| go-clean | codex | baseline-1 | counted | `health.go:31` | medium | B |
| go-clean | codex | baseline-1 | counted | `health.go:35` | medium | A |
| go-clean | codex | baseline-1 | counted | `health_test.go:28` | low | C |
| go-clean | codex | baseline-1 | superseded | `health.go:31` | medium | B |
| go-clean | codex | baseline-1 | superseded | `health.go:35` | high | A+ |
| go-clean | codex | baseline-1 | superseded | `health_test.go:27` | low | C |
| go-clean | codex | baseline-2 | counted | `health.go:31` | medium | B |
| go-clean | codex | baseline-2 | counted | `health.go:35` | medium | A |
| go-clean | codex | baseline-2 | counted | `health_test.go:28` | low | C |
| go-clean | codex | baseline-2 | counted | `health_test.go:36` | low | D |
| go-clean | codex | baseline-3 | counted | `health.go:31` | medium | B |
| go-clean | codex | baseline-3 | counted | `health.go:35` | medium | A |
| go-clean | codex | baseline-3 | counted | `health_test.go:17` | low | C |
| go-clean | codex | baseline-3 | counted | `health_test.go:36` | low | D |
| go-clean | codex | skill-1 | counted | `health.go:31` | high | B |
| go-clean | codex | skill-1 | counted | `health.go:35` | high | A |
| go-clean | codex | skill-1 | counted | `health_test.go:17` | medium | C |
| go-clean | codex | skill-1 | counted | `health_test.go:36` | low | D |
| go-clean | codex | skill-1 | superseded | `health.go:31` | medium | B |
| go-clean | codex | skill-1 | superseded | `health.go:35` | high | A+ |
| go-clean | codex | skill-1 | superseded | `health_test.go:27` | medium | C |
| go-clean | codex | skill-2 | counted | `health.go:31` | high | B |
| go-clean | codex | skill-2 | counted | `health.go:35` | high | A |
| go-clean | codex | skill-2 | counted | `health_test.go:28` | medium | C |
| go-clean | codex | skill-2 | counted | `health_test.go:36` | medium | D |
| go-clean | codex | skill-3 | counted | `health.go:31` | medium | B |
| go-clean | codex | skill-3 | counted | `health.go:35` | high | A |
| go-clean | codex | skill-3 | counted | `health_test.go:28` | medium | C |
| go-clean | codex | skill-3 | counted | `health_test.go:36` | low | D |
| java-clean | codex | baseline-1 | counted | `BillSplitterTest.java:10` | low | H |
