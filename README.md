# engineering-standards

One skill with engineering standards for code changes and code reviews in Claude Code and OpenAI Codex.

## Install

```bash
npx skills add abylkhaiyrov/engineering-standards
```

This installs into the current project. Add `-g` to install for all your projects.

Or use the installer, which installs for your user:

```bash
git clone https://github.com/abylkhaiyrov/engineering-standards.git
cd engineering-standards
./install.sh            # both; or ./install.sh claude, ./install.sh codex
```

It installs to `~/.claude/skills` (or under `$CLAUDE_CONFIG_DIR`) and `~/.agents/skills`. To update, run `git pull` and rerun it. A different installed copy is replaced only after you confirm or pass `--force`, and it is backed up first.

## Results (v0.2)

**Under the criteria fixed before the run, no benefit is claimed for either agent.** With Claude Code the skill's tests caught more broken versions than a one-line request for tests. With Codex they did not.

Broken versions of the code caught by the tests the agent wrote, 13 change tasks, 3 runs each:

| | baseline | tests-prompt | skill |
|---|---|---|---|
| Claude Code (`claude-sonnet-5-6`) | 80/195 | 170/195 | 193/195 |
| Codex (`gpt-6.2-sol`) | 51/195 | 163/195 | 150/195 |

`baseline` has no skill. `tests-prompt` has no skill and one line: "Write unit and end-to-end tests for every behavior change."

- **The rule on tests,** fixed before the run: the skill's effect is confirmed only if its tests catch more than those of `tests-prompt`. Claude Code: confirmed. Codex: **not confirmed**.
- **Against baseline** the skill catches far more, mostly because without being asked the agents often wrote no tests: 21 of 39 runs with Claude Code, 28 of 39 with Codex.

| Criterion, baseline -> skill | Claude Code | Codex |
|---|---|---|
| Finds more defects or catches more broken versions | found 44/72 -> 44/72, caught 80 -> 193: pass | found 48/72 -> 53/72, caught 51 -> 150: pass |
| No more findings on clean cases | 0 -> 0: pass | 18 -> 18: pass; holdout 10 -> 11: **fail** |
| Input tokens at most +25% | +26%, holdout +30%: **fail** | +16%, holdout +10%: pass |
| Benefit | **no** | **no** |

Every change run passed every hidden test. No run timed out. Median time of a change run, baseline / tests-prompt / skill: Claude Code 46 / 65 / 56 s, Codex 75 / 115 / 78 s.

Read this with its limits:

- A small sample, no statistical significance.
- The run was graded twice. The grader frozen before the run gave Codex 130 against 128, which would have confirmed the effect. It had flaws; the fixes, made after the scores were seen, gave 150 against 163. [Every difference and its cause](benchmarks/v2/case-audit.md#after-the-full-run).
- 17 suites still fail on the reference solution and count as catching nothing, some through the benchmark's own flaws. With alternative references for three tasks, Codex is 175 (skill) against 178: the same verdict, by a margin that does not tell the two apart.

[Full report](benchmarks/results/v2/report.md) · [result of every run](benchmarks/results/v2/runs.jsonl) · [review of side findings](benchmarks/results/v2/findings-review.md) · [method and limitations](benchmarks/README.md)

## Results (v0.1)

These numbers are for v0.1.

**The skill did not improve any measured result, and it cost more tokens and time. The quality of the tests the agents wrote was not measured.**

With Claude Code it did slightly worse. In all three runs of one upload task it checked file content and failed one hidden test: it uploads `Report.PDF` with content that is not a PDF. The skill rejected the file under its rule to check upload content; the task specified only the name and the size. It also raised three findings on a clean case, against none without it.

Each case ran with and without the skill on the same agent, model and task.

<!-- results:start -->
Sample: 24 cases, 3 runs per case and condition. Claude Code (2.1.358, `claude-sonnet-5-6`, effort medium), 2026-12-29; Codex (codex-cli 0.171.0, `gpt-6.2-sol`, effort medium), 2026-12-29.

| Measure | Claude Code baseline | Claude Code skill | Codex baseline | Codex skill |
|---|---|---|---|---|
| Planted defects found | 36/36 (100%) | 36/36 (100%) | 36/36 (100%) | 36/36 (100%) |
| Hidden tests passed | 153/153 (100%) | 150/153 (98%) | 153/153 (100%) | 153/153 (100%) |
| Hidden tests passed, holdout | 60/60 (100%) | 57/60 (95%) | 60/60 (100%) | 60/60 (100%) |
| Findings on clean cases | 0 in 12 runs | 3 in 12 runs | 12 in 12 runs | 12 in 12 runs |
| Findings on clean cases, holdout | 0 in 3 runs | 3 in 3 runs | 11 in 3 runs | 12 in 3 runs |
| Other findings, not scored | 12 | 63 | 59 | 67 |
| Runs that timed out | 0 | 1 | 0 | 0 |

Cost, mean per run. Input includes cached tokens.

| Per run, baseline -> skill | Claude Code review | Claude Code change | Codex review | Codex change |
|---|---|---|---|---|
| Input tokens | 49978 -> 84098 (+68%) | 146959 -> 254682 (+73%) | 55590 -> 86687 (+56%) | 129895 -> 208371 (+60%) |
| Uncached input tokens | 8117 -> 12642 (+56%) | 14286 -> 24280 (+70%) | 16054 -> 22771 (+42%) | 19825 -> 22483 (+13%) |
| Output tokens | 622 -> 1416 (+128%) | 5111 -> 8822 (+73%) | 459 -> 681 (+48%) | 2036 -> 2708 (+33%) |
| Seconds | 8 -> 15 (+81%) | 37 -> 82 (+123%) | 18 -> 24 (+35%) | 55 -> 85 (+55%) |

Change runs that added test code, baseline -> skill: Claude Code 13 of 24 -> 24 of 24; Codex 9 of 24 -> 24 of 24. This counts code, not its quality.
<!-- results:end -->

Read this with its limits:

- A small sample, no statistical significance. The cases were written by one author with AI assistance.
- Without the skill, both agents already found every planted defect and passed every hidden test, so these cases could not show a gain there.
- One clean Go case drew almost all findings on clean cases. A [review by hand](benchmarks/results/full/clean-review.md) confirmed none of the counted ones as a defect.
- Claude Code's time on change tasks includes one run that hit the 600-second timeout. Without that run it is 37 -> 60 seconds (+62%).
- Shell here-documents failed in Claude Code's sandbox. This may have inflated cost more with the skill, because with it the agent writes more tests. Codex rarely hit the failure, and its cost rose too.

[Full report](benchmarks/results/full/report.md) · [result of every run](benchmarks/results/full/runs.jsonl) · [method and limitations](benchmarks/README.md)

Raw agent logs are not published.

## Usage

The agent can load the skill on its own. To invoke it explicitly:

- Claude Code: `/engineering-standards review the changes in src/`
- Codex: `$engineering-standards review the changes in src/`

To require it in a project, copy the block from [templates/agent-instructions.md](templates/agent-instructions.md) into the project's `CLAUDE.md` (Claude Code) or `AGENTS.md` (Codex).

## What it checks

- **Changes:** only the requested behavior, with unit and end-to-end tests, and a short report of what was and was not verified.
- **Reviews:** no edits; findings with file, line, impact, fix and severity. Missing tests are mentioned once.
- **Domains, loaded only for a concrete risk:** [security](skills/engineering-standards/references/security.md), [testing](skills/engineering-standards/references/testing.md), [architecture](skills/engineering-standards/references/architecture.md), [backend](skills/engineering-standards/references/backend.md), [frontend](skills/engineering-standards/references/frontend.md), [AI and ML](skills/engineering-standards/references/ai-ml.md), [DevOps](skills/engineering-standards/references/devops.md).
- **Always:** no unrun checks reported as passed, no weakened tests, no secrets in code, no destructive operations without approval, no invented APIs, no swallowed errors.

## Contributing

Benchmark cases are the most useful contribution and need no paid model. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE)
