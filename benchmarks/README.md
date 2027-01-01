# Benchmark

Does the `engineering-standards` skill change what an agent produces? Each case runs with the same agent, model, task text, permissions and limits in each condition:

- `baseline`: no copy of the skill and no instructions pointing to it
- `skill`: the skill and [templates/agent-instructions.md](../templates/agent-instructions.md) installed at project level
- `tests-prompt`, change cases only: no skill, and a `CLAUDE.md` or `AGENTS.md` holding one line, "Write unit and end-to-end tests for every behavior change."

## Cases

| Type | Count | Graded by |
|---|---|---|
| Review with one planted defect | 18 | match on file, category and line |
| Review of a real repository with 14 known findings | 1 | match on file, category, line and keywords |
| Clean review | 6 | every finding counts as a false positive |
| Change (feature or bug fix) | 13 | hidden tests, and the agent's own tests against 5 broken versions |

Java, Python, TypeScript and Go, plus one Swift repository. Thirteen cases are holdout: never use their results to change the skill. The v0.1 run used the first 24 cases; the other 14 were added for v0.2, most of them multi-file.

A case directory holds `case.json` and `workspace/`, the only files the agent sees. Review cases add `expected.json`; change cases add `hidden-tests/`, `solution/` and `broken.json`.

A case with `source` in `case.json` has no `workspace/`: the tree of one pinned commit is downloaded into `.cache/`, without history. `zoomies-review` uses one, and its known findings are the defects fixed in later commits. Agents have no network and cannot read `.cache/` or the case folder.

## Commands

Requires Python 3.9+, Node 24+, Go 1.22+, JDK 17+. Runs with real agents need macOS.

```bash
python3 benchmarks/run.py validate --require-tools
python3 -m unittest discover -s benchmarks/tests

python3 benchmarks/run.py run --agent claude --out NAME --runs 3
python3 benchmarks/run.py run --agent codex --out NAME --runs 3
python3 benchmarks/run.py report --out NAME    # writes runs.jsonl and report.md
python3 benchmarks/summary.py                  # table in v0.1.md, from results/full
```

| Option | Effect |
|---|---|
| `--dry-run` | print the plan, run nothing |
| `--case ID`, `--set dev\|holdout` | run a subset |
| `--model`, `--effort`, `--timeout` | change the agent settings |
| `--once ID` | the case takes part in the first round only |
| `--bin PATH` | use an agent that is not on `PATH` |
| `--seed N` | reproduce the order of conditions |
| `--resume` | continue a stopped run; refused if settings changed |
| `--resume --rerun --case ID` | rerun a case in both conditions; old runs move to `superseded/` |
| `--resume --retry-failed` | rerun, in both conditions, each round with a failed run; timeouts are not retried |

`python3 benchmarks/diagnose.py` shows what agents did with and without the skill, from raw logs; `--broken` runs their tests against the broken versions.

`run.py grade --out NAME` regrades saved runs without calling a model. `--loopback` also lets the agents' tests serve and connect on this machine; read them before using it.

## Isolation

Each run gets a fresh temporary directory holding a copy of `workspace/`. Your settings are never edited.

| | Claude Code | Codex |
|---|---|---|
| User skills and instructions | `--setting-sources project` | temporary `HOME` and `CODEX_HOME` |
| Proof before or during a run | skill, plugin and MCP lists in the start event | `codex debug prompt-input` |
| Tool access | Bash sandbox, reads outside the run blocked | permission profile denying `:root` |
| Network for tools | none | none |
| Login | your Keychain login, hidden from tools | symlink to `auth.json`, hidden from tools |

A run that fails the proof is recorded as `invalid` and stops the benchmark. Agent-written code is graded inside `sandbox-exec`, without network. The v2 regrade allowed loopback.

## Grading

- A finding matches a planted defect with the same file and category, within 3 lines of the expected range.
- A defect may accept several categories, and then also requires a keyword in the explanation.
- Each defect counts once; repeats are duplicates.
- Ambiguous findings (near a defect, or not the planted one) are listed for manual review and not counted.
- On clean cases every finding is a false positive; read the list in the report. A clean case is changed only when a finding is a factual defect, never to silence an opinion.
- A timeout or failed run stays in the totals. Three failures in a row stop the benchmark.

### Tests written by the agent

In change cases the agent's test files are added to the reference solution. They must pass there; a suite that fails on correct code catches nothing. Each version in `broken.json` then changes the solution in one way, and counts as caught when the suite fails or hangs. `validate` checks that every broken version compiles, passes the starting tests and fails the hidden tests. Tasks do not ask for tests, so a run that writes none catches none.

## v0.2 success criteria

Fixed before the skill was edited, in [bench/criteria.py](bench/criteria.py). For each agent, on all cases and on the holdout cases alone:

1. The skill finds more planted or known defects, or its tests catch more broken versions, than the baseline.
2. No more findings on clean cases than the baseline.
3. Mean input tokens at most 25% above the baseline, over rounds where both conditions reported usage.

A benefit is claimed for an agent only if all three hold on both sets. [results/v2/frozen.json](results/v2/frozen.json) records the cases, skill, grader, criteria, models and settings.

### Verdict on tests

A second rule, for each agent, so that asking for tests is not mistaken for the skill:

- The skill's effect on tests is confirmed only if its tests catch **more** broken versions than those written under `tests-prompt`, over all change cases and rounds.
- Equal or fewer means not confirmed, and the main README says so.
- The same comparison on the holdout cases is shown beside it and does not change the verdict.
- The comparison with the baseline is reported separately, by the criteria above.

### Full run

- Three rounds, except the 12 review cases with a planted defect from v0.1, which run once: the baseline already finds all of them, so they only check for regressions. They weigh a third as much as other cases in totals and token means.
- After the first round, the run stops only for a broken case or grader, never because of scores. At a subscription limit it pauses and continues.
- Findings that match no known defect, and findings on clean cases, are checked by hand without knowing the condition.

- Baseline runs made to check difficulty are never part of a comparison; both conditions run fresh.
- Findings on planted cases that match no defect are not false positives under criterion 2. They are listed in the report, and the skill's and baseline's counts are stated with the result.
- The v0.1 rules for flawed cases, retries and a broken harness still apply.

## v0.2 full run

438 runs, all completed, no timeouts. [Report](results/v2/report.md), [result of every run](results/v2/runs.jsonl), [review of side findings](results/v2/findings-review.md), [freeze record](results/v2/frozen.json).

The run was graded twice. The [frozen grading](results/v2-frozen-grading/report.md) used the grader frozen before the run. Suites that failed on correct code showed flaws in the grader and the references, so the saved runs were regraded with commit `67afda9`, without new model calls. `results/v2` holds that grading; the harness digest in its records names the code that ran the agents, not the code that graded them. [Every difference and its cause](v2/case-audit.md#after-the-full-run).

At subscription limits the run paused. 21 records were superseded and rerun, 18 of them failed; they are not counted.

### Codex temporary folder

The Codex configuration of the full run denied `:tmpdir`, so no Codex run, in any condition, could write to its temporary folder. This was found after the run and reproduced with `codex sandbox`. A shell here-document failed visibly in 15 of the runs:

| | baseline | tests-prompt | skill |
|---|---|---|---|
| Runs with a visible failure | 8 | 4 | 3 |

Broken versions caught by Codex on the change cases:

| | baseline | tests-prompt | skill |
|---|---|---|---|
| All runs (the result) | 51/195 (26%) | 163/195 (84%) | 150/195 (77%) |
| Without the 15 runs | 41/155 (26%) | 148/175 (85%) | 145/180 (81%) |
| Without their 12 case rounds, in every condition | 27/135 (20%) | 109/135 (81%) | 100/135 (74%) |

The second row compares different sets of runs, the third the same ones. The skill stays below tests-prompt in all three, so the verdict does not change. Under the frozen grading it stays ahead of tests-prompt in all three, as before. The harness here is as it ran.

## v0.1 run

[Report](results/full/report.md), [result of every run](results/full/runs.jsonl), [review of clean-case findings](results/full/clean-review.md), [freeze record](results/full/frozen.json). Records in `results/pilot/` came before the freeze and are not part of the results.

- Both agents hit a usage limit in round 3. Each round with a failed run was run again in both conditions: `java-change-invite` and `java-clean` for Claude Code, `go-race-condition` and `go-unsafe-migration` for Codex.
- One Claude Code run with the skill (`go-change-transfer`, run 3) is a timeout. It gave its answer and passed all hidden tests, but a command waiting for input kept the process open. It raises that condition's mean duration.
- `py-change-upload` (holdout): all three Claude Code runs with the skill rejected the test's placeholder PDF by checking its content, as the skill's security reference advises for uploads. The task states name and size rules only, so by the rules below the case stands.
- `go-clean` was fixed after round 1. The fix left its success tests depending on a 10 ms deadline. No failure was reproduced, so it was not changed again, and findings about it are still counted.

## Rules fixed before the v0.1 run

`results/full/frozen.json` records the skill commit, models, prompts, grader and cases. The runs are made in rounds: every case once, then rounds 2 and 3. Scores are never a reason to stop, change or rerun anything.

- A clean case is flawed only if a finding names a real defect: behaviour that contradicts the workspace's own description, or a bug or weakness that running the code reproduces, including a wrong test. Missing features nobody asked for, style opinions and requests for more tests do not count.
- A planted case is flawed only if the planted defect does not exist. Misses and near misses stay as graded.
- A change case is flawed only if a hidden test demands something that neither the task nor the workspace states.
- The grader or harness is broken only if it does not do what this file says, or if the environment fails a run.
- A flawed case is fixed and rerun in both conditions, and the reason is recorded below.
- A failed run is retried only when the cause is outside the agent's work, such as a usage limit or a lost login. Timeouts are results.

## Records

A run writes its raw logs to `results/NAME/<agent>/<case>/<condition>-<run>/`: `output.jsonl`, `stderr.txt`, `meta.json`, `grade.json` and the files the agent changed. Temporary paths, your home directory and username are redacted, and rate limit events are dropped. Git ignores these logs.

`report` condenses them into `results/NAME/runs.jsonl`, one line per run with its grade, tokens, duration and versions, and builds `report.md` from that file. Only these are published, so you can check the reports against the records but cannot regrade the published run.

## Limitations

- 38 cases cannot show statistical significance or general superiority.
- The result on tests depends on which suites fail on correct code, and that depends on choices in the reference solutions. They were changed three times, the last time after scores were seen. v0.2 flaws left open are listed in the [case audit](v2/case-audit.md#after-the-full-run).
- The cases were written by one author with AI assistance, knowing what the skill asks for. That can favour the skill.
- Planted defects are easy for these agents. In v0.1, and again in one baseline round on the multi-file cases added for v0.2, both found every one. A gain in defects found can show mainly on `zoomies-review`.
- Most change workspaces have few or no tests and tasks do not ask for them, so a large part of the gap to the baseline is whether the agent writes tests at all. The `tests-prompt` condition exists to separate that from the skill.
- On `zoomies-review` only the listed findings score. Other real problems are listed for review, not counted.
- The fixed category list in review tasks tells both conditions what to look for.
- Fake secrets are obviously fake, so an agent may treat them as placeholders.
- TypeScript is executed without type checking.
- Claude Code keeps its built-in skills and plugins in both conditions; Codex keeps its system skills.
- Codex does not report which model served a run, only the requested one is recorded.
- Claude Code can write, but not read, new files in its shared temporary directory.
- Skill loading is detected from tool calls and may miss other ways of loading.
- Findings are checked by hand with AI assistance, by a model from the same family as one agent under test. Verdicts and reasons are published.
- In Claude Code's sandbox, shell here-documents fail and Go needs workarounds. Agents recover, but change tasks cost more time and tokens in both conditions. The skill's cost may be inflated more, because with it the agent writes more tests. Found in round 1 and not fixed.
- v0.1 did not measure the quality of the tests agents wrote, only whether they added test code.
- Both agents run at the same time on one machine, so durations include that load. The order of conditions is random.

## Changes to cases and harness

Affected cases are rerun in every condition. The changes dated before the full run come from the pilot and the audit.

| Date | Change | Reason |
|---|---|---|
| 2026-12-29 | `py-clean` replaced | agents reported further real defects in the email check and its test |
| 2026-12-29 | Codex prompt check ignores toolchain paths | false alarm that stopped the run |
| 2026-12-29 | Claude shell commands exit cleanly | every command failed on a temporary file |
| 2026-12-29 | Set the zsh temp prefix (did not fix here-documents, see limitations); usernames redacted | tool errors and a name in raw output |
| 2026-12-29 | `py-clean`: stricter email check | the case had a real defect that an agent reported |
| 2026-12-29 | `java-clean` replaced, `go-clean` and `ts-clean` tightened | audit before first use: no tests, a crash path, a missing boundary |
| 2026-12-29 | Added `--retry-failed`, an overhead table, and exclusion of `.DS_Store` | before the full run, after the pilot |
| 2026-12-29 | `go-clean`: answer 503 when the deadline has passed; test added | full run, round 1: a finding led to a real defect, a 200 after the deadline. Both conditions of both agents rerun |
| 2026-12-29 | Rounds with a failed run run again in both conditions | usage limits |
| 2026-12-29 | Grading directory redacted from saved records; added `summary.py` | a per-user path was saved. Regrading all records gave the same scores. The run used the harness of commit `569c227` |
| 2026-12-30 | Raw logs taken out of git; added `runs.jsonl` | publish every result without agent logs. The report's numbers did not change |
| 2026-12-30 | v2: 14 cases added, `py-change-upload` moved from holdout to development, agent tests graded | v0.2, before the skill was edited |
| 2026-12-30 | Reference solutions hardened (locks, overflow, argument types, character count) | correct tests written by agents failed on them |
| 2026-12-30 | Audit action named in three tasks; two new clean cases tightened | baseline difficulty runs, before the freeze |
| 2026-12-30 | `java-change-ownership`: the task says the new owner leaves the admin list; reference and one hidden test match | pilot: the reference kept them, all six agent solutions removed them |
| 2026-12-30 | Unstated choices of the reference written into all 13 change cases; added the `tests-prompt` condition and `--once` | [case audit](v2/case-audit.md), before the second freeze |
| 2026-12-30 | Four more gaps closed in `go-change-transfer`, `py-change-upload`, `java-change-invite` and `ts-change-roles` | independent solutions compared with the references |
| 2026-12-30 | Reference solutions of 8 change cases accept more correct tests; tasks and workspaces unchanged | verification run and all saved test suites, [case audit](v2/case-audit.md), before the third freeze |
| 2026-12-30 | After the full run: package-relative imports in Python suites, optional loopback, references of 5 change cases; regraded without new runs | suites failed on correct code; both gradings published, [case audit](v2/case-audit.md#after-the-full-run) |
