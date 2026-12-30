# Audit of the change cases

Done before the full run. The pilot showed that `java-change-ownership` depended on a behavior that nothing stated, so all 13 change cases were checked for the same flaw: the reference, a hidden test or a broken version relying on a behavior that neither the task nor the workspace states. Skill results played no part.

## Method

1. Each reference, hidden test and broken version was read against its task and workspace.
2. Independent solutions: one per case and agent, written from the task and workspace only, without the skill and with the same isolation as a benchmark run. The agents had no access to references, hidden tests or broken versions.
3. Each solution was run against the hidden tests, its own tests against the reference, and its code was read next to the reference.
4. Where a statement changed behavior, those solutions were written again.

## Results

- All 26 independent solutions passed the hidden tests, before and after the fixes below.
- 9 of them came with tests. 2 of those suites failed on the reference, each on a choice the case had left open (`py-change-upload`, `go-change-transfer`).
- The 4 solutions written again for those two cases pass the hidden tests, and their tests pass on the reference.
- The older `go-change-transfer` suite still fails: it expects an empty id to be `ErrInvalidAccount`, which the task now rules out.

## Fixes

"Order" means the task now says which check comes first. "Concurrency" means the workspace now says that calls run concurrently.

| Case | From reading the case | From the independent solutions |
|---|---|---|
| `go-change-share` | order; concurrency | |
| `go-change-transfer` | order; overflow is `ErrInvalidAmount`; concurrency | an id without an account, empty included, is `ErrNotFound` |
| `go-change-archive` | order; a failed publish leaves the project archived; concurrency | |
| `java-change-cancel` | order; concurrency | |
| `java-change-invite` | order; a null address is invalid; concurrency | the reference accepted a non-breaking space despite "no whitespace": reference fixed, one hidden input added |
| `java-change-ownership` | the new owner leaves the admin list (pilot); order; a failed notification keeps the transfer; concurrency | |
| `py-change-coupon` | order | |
| `py-change-upload` | order; control characters are rejected, and the reference now rejects only those | a colon, and a name that is only an extension, are rejected: reference fixed, two hidden inputs added |
| `py-change-refund` | order; concurrency | |
| `py-change-void` | order; a void invoice ignores the reason; a missing reason is invalid; concurrency | |
| `ts-change-rename` | order; length is in code points; concurrency | |
| `ts-change-report` | order; `client.get` has its own timeout | |
| `ts-change-roles` | order; concurrency | "the owner rule" could mean either of two rules: reworded, same behavior |

A choice that no reader and no solution touched can still be open. No run made before these fixes is used in the comparison.
