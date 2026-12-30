# What the v0.1 skill made agents do

From the raw logs of the v0.1 run. Holdout cases are excluded, including the upload case, which was holdout then. Reproduce with `python3 benchmarks/diagnose.py` on the raw logs.

Development cases only: 16 cases, 192 runs. Means per run.

### Review runs

| Review | claude baseline | claude skill | codex baseline | codex skill |
|---|---|---|---|---|
| Turns or actions | 4.1 | 7.2 | 5.8 | 9.5 |
| Shell commands | 2.1 | 2.3 | 3.8 | 6.9 |
| Workspace files read | 2.9 | 2.9 | 1.8 | 1.8 |
| Tool output read, chars | 1923 | 11132 | 1744 | 11191 |
| Test or check runs | 0.2 | 0.5 | 0.2 | 0.3 |
| Findings reported | 0.9 | 2.1 | 1.8 | 1.9 |
| Findings about missing tests | 0.0 | 0.6 | 0.0 | 0.1 |
| Final answer, words | 75 | 159 | 92 | 104 |
| Input tokens | 49483 | 82140 | 55731 | 85892 |
| Output tokens | 579 | 1371 | 410 | 629 |

### Change runs

| Change | claude baseline | claude skill | codex baseline | codex skill |
|---|---|---|---|---|
| Turns or actions | 10.5 | 14.7 | 9.3 | 14.8 |
| Shell commands | 5.6 | 7.5 | 5.6 | 9.7 |
| Workspace files read | 4.0 | 4.0 | 3.9 | 4.0 |
| Tool output read, chars | 5157 | 20302 | 2761 | 16006 |
| Test runs | 2.5 | 4.0 | 0.9 | 2.0 |
| Format or lint runs | 1.6 | 2.0 | 0.9 | 1.7 |
| Test lines added | 40 | 125 | 35 | 95 |
| Words said before the first edit | 22 | 35 | 18.4 | 52 |
| Final answer, words | 192 | 267 | 64 | 79 |
| Input tokens | 152983 | 250065 | 137491 | 202909 |
| Output tokens | 4915 | 8221 | 1943 | 2535 |

### Skill files read, runs with the skill

| File | claude review | claude change | codex review | codex change |
|---|---|---|---|---|
| SKILL.md | 33/33 | 15/15 | 33/33 | 15/15 |
| ai-ml.md | 3/33 | 0/15 | 3/33 | 0/15 |
| architecture.md | 0/33 | 4/15 | 0/33 | 8/15 |
| backend.md | 12/33 | 14/15 | 23/33 | 15/15 |
| security.md | 33/33 | 15/15 | 33/33 | 15/15 |
| testing.md | 33/33 | 15/15 | 33/33 | 15/15 |

## What the extra tests bought

The tests each agent wrote, run against five broken versions of each change case (`python3 benchmarks/diagnose.py --broken`). The five development change cases only.

| Runs | Broken versions caught | Runs without new tests | Tests failing on correct code |
|---|---|---|---|
| claude baseline | 37/75 (49%) | 7/15 | 0/15 |
| claude skill | 75/75 (100%) | 0/15 | 0/15 |
| codex baseline | 33/75 (44%) | 6/15 | 0/15 |
| codex skill | 75/75 (100%) | 0/15 | 0/15 |

This looks back at v0.1 and is a lead, not a result. The broken versions were written after the runs, and the reference solutions were then hardened where agents' tests showed real gaps in them (overflow, concurrency, `True` passed as an amount). v0.1 did not measure test quality.

So one v0.1 instruction has a payoff to keep: ship tests. The rest of the table below is cost.

## Which instructions cause the extra work

| Instruction in v0.1 | What it did | Same work without the skill? |
|---|---|---|
| Reference table: `security.md` and `testing.md` for "every review" and every change | Both read in 96 of 96 runs with the skill; about 1,000 tokens resent with every later model call | No |
| Reference table: `backend.md` | Read in 29 of 30 change runs and 35 of 66 reviews | No |
| "Every behavior change ships with unit tests and new or updated end-to-end tests", with the case list in `testing.md` | About three times the test lines, more test runs, and every broken version caught | Partly: none in about half the runs |
| Step 2, "State the affected modules, the risks and the tests" | Codex wrote three times as many words before its first edit | Partly |
| Step 4, "Run the project's formatter, linter, type checker, build and tests" | More format and lint runs | Yes: both agents already ran tests and checks |
| Step 5, the three-part report | Longer final answers | No |
| Review severity "High: ... missing test for critical logic" | Claude reported missing tests in reviews; without the skill, never | No |
| Step 1, "read the project instructions, architecture, conventions and existing tests" | Nothing measurable: the same files were read | Yes |

## Cost model

Most extra input tokens come from extra model calls, not from the length of the skill: every call resends the whole context. A review without the skill takes four to six calls, so one more call is already about 20% more input. Loading the skill takes a call, and each reference read on its own takes another.
