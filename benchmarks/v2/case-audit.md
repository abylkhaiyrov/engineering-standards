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

## Verification run and saved test suites

After the second freeze, one run of `java-change-ownership` in each condition on each agent was made to check the case. All six passed the hidden tests, but two Codex suites, one with the skill and one with `tests-prompt`, failed on the reference. The audit above had missed two flaws in it: its lock covered only one service instance, and it looked up the account of someone who was not a member.

The audit had checked too few correct tests, so all saved agent-written suites for change cases, from v0.1, v0.2 pilot and these checks, were then run against the references (no model calls). 18 of 99 failed. Where the reference was at fault it was fixed, together with the same pattern in other cases. Tasks and workspaces did not change, so what agents see did not change either.

| Reference flaw | Cases |
|---|---|
| lock covered one service instance | `java-change-cancel`, `java-change-invite`, `java-change-ownership`, `py-change-refund`, `py-change-void` |
| account looked up for a non-member | `java-change-ownership` |
| `MailException` lost if the rollback failed too | `java-change-invite` |
| storage key with a slash, without the extension | `py-change-upload` |
| input of the wrong type was not a `ValidationError` or `InvalidAttachment` | `ts-change-rename`, `ts-change-report`, `py-change-upload` |

10 suites still fail, and none of that is a reference flaw: 8 test behavior that nobody asked for (content checks of attachments, retry delays, a second timeout), and 2 predate a statement that now settles the point.

The six suites of the verification run were then graded again, and the benchmark was frozen a third time.

A choice that no reader, solution or saved test touched can still be open. No run made before these fixes is used in the comparison.

## After the full run

Under the [frozen grading](../results/v2-frozen-grading/report.md) 42 suites failed on the reference. Some failed through flaws of the grader or the references. Those were fixed (commit `67afda9`) and every saved run was regraded without new model calls. This was done after the scores were seen.

27 suites changed their grade: 26 now pass on the reference and one no longer does. Each was graded again with the old grader and one change at a time; all 27 frozen grades reproduced. Every change moves a suite between 0 and 5 broken versions caught.

| Cause | Case | Claude Code suites | Codex suites |
|---|---|---|---|
| test imports from a package folder did not load | `py-change-refund` | tests-prompt 1, 3 | |
| same | `py-change-void` | tests-prompt 1 | |
| needs the import fix and the reference fix | `py-change-void` | tests-prompt 2 | |
| end-to-end test could not listen on loopback | `ts-change-report` | tests-prompt 1, 2, 3 | |
| reference: whitespace-only stem of a file name | `py-change-upload` | tests-prompt 2, 3 | |
| reference: `void` needed a reason argument and returned its own copy | `py-change-void` | skill 2 | baseline 1, 2, 3; skill 1, 2, 3; tests-prompt 1, 2, 3 |
| reference: lock held over the input checks | `java-change-invite` | | skill 1; tests-prompt 2, 3 |
| reference: refunds read lazily | `py-change-refund` | | skill 2; tests-prompt 1 |
| reference: stored member not read back | `ts-change-roles` | tests-prompt 1 | tests-prompt 1 |
| the same change, in the other direction: now fails | `ts-change-roles` | | skill 1 |

| Broken versions caught, of 195 | baseline | tests-prompt | skill |
|---|---|---|---|
| Claude Code, frozen | 80 | 120 | 188 |
| Claude Code, regraded | 80 | 170 | 193 |
| Codex, frozen | 36 | 128 | 130 |
| Codex, regraded | 51 | 163 | 150 |

### Still failing on the reference

17 suites. They count as catching nothing.

| Suite | It requires | Judgement |
|---|---|---|
| claude `java-change-invite` tests-prompt 2 | a thread in a waiting state | how the code is built |
| claude `java-change-invite` tests-prompt 3 | a slow send does not block other addresses | not asked |
| claude `ts-change-roles` tests-prompt 2 | a stalled organisation does not block another | not asked |
| claude `ts-change-rename` tests-prompt 2, 3 | its helper module next to the test | **grader flaw**: helper files are not copied |
| codex `go-change-transfer` skill 3, tests-prompt 3 | a transfer to a negative balance succeeds | **reference flaw**: the overflow check itself overflows |
| codex `py-change-upload` skill 3 | data that is not bytes is an `InvalidAttachment` | not stated |
| codex `java-change-ownership` skill 3 | an account lookup on a self-transfer | how the code is built |
| codex `ts-change-rename` skill 1, 2, 3; tests-prompt 1, 2 | an exact list of repository calls | how the code is built, but the reference calls `roleOf` twice without need |
| codex `ts-change-rename` tests-prompt 3 | another rename finishes while a save is stalled | how the code is built |
| codex `ts-change-roles` tests-prompt 3 | `ConflictError` in an organisation that has no owner | the task does not settle it |
| codex `ts-change-roles` skill 1 | no read after the save | how the code is built |

The two flaws in bold and the second `roleOf` call were found after the regrade. They are left as they are, so that the reports match the committed cases.

### How far reference choices move the result

In a copy, three references were changed: `ts-change-rename` calls `roleOf` once and refuses a viewer before reading the project, `go-change-transfer` checks overflow only for a positive balance, and `py-change-upload` rejects data that is not bytes. All runs of those cases, in every condition, were graded against the copies. No suite that passed before failed.

| Broken versions caught, of 195 | tests-prompt | skill |
|---|---|---|
| Codex, regraded | 163 | 150 |
| Codex, with the three copies | 178 | 175 |

Claude Code does not change on these cases. Copying its two helper modules would add 10 to its `tests-prompt` (170 to 180). Neither verdict changes, but the margin with Codex is 3 broken versions. These copies are not in the repository and not in any published number.
