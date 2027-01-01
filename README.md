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

**With Codex the skill is not better than just asking for tests.** Its tests caught fewer broken versions than those written after a one-line request: 150 against 163 of 195. With Claude Code they caught more: 193 against 170. Under the criteria fixed before the run, no benefit is claimed for either agent.

Broken versions of the code caught by the tests the agent wrote, 13 change tasks, 3 runs each:

| | baseline | tests-prompt | skill |
|---|---|---|---|
| Claude Code (`claude-sonnet-5-6`) | 80/195 | 170/195 | 193/195 |
| Codex (`gpt-6.2-sol`) | 51/195 | 163/195 | 150/195 |

`baseline` has no skill. `tests-prompt` has no skill and one line: "Write unit and end-to-end tests for every behavior change."

- **The rule on tests,** fixed before the run: the skill's effect is confirmed only if its tests catch more than those of `tests-prompt`. Claude Code: confirmed. Codex: **not confirmed**. On the holdout cases alone, skill against tests-prompt: Claude Code 60 against 45 of 60, Codex 45 against 50.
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
- The cases were written by one author with AI assistance, knowing what the skill asks for. That can favour the skill.
- Findings were checked by hand with AI assistance, by a model from the same family as one of the agents under test.
- No Codex run could write to its temporary folder. Without the 15 runs where a command failed because of it, the verdict is the same. [Details](benchmarks/README.md#codex-temporary-folder).
- The run was graded twice. The grader frozen before the run gave Codex 130 against 128, which would have confirmed the effect. It had flaws; the fixes, made after the scores were seen, gave 150 against 163. [Every difference and its cause](benchmarks/v2/case-audit.md#after-the-full-run).
- 17 suites still fail on the reference solution and count as catching nothing, some through the benchmark's own flaws. With alternative references for three tasks, Codex is 175 (skill) against 178: the same verdict, by a margin that does not tell the two apart.
- Claude Code's confirmed result is narrow. Among test suites that pass on the reference, `tests-prompt` caught 170/170 and the skill 193/195. The gap comes from 5 `tests-prompt` suites that fail on the reference, two of them through a grader flaw. Without that flaw it would be 180 against 193.
- Observed after the run, not a criterion fixed before it: compared with `tests-prompt`, the skill added less test code and was faster. Mean test lines: Claude Code 146 vs 177, Codex 125 vs 221. Median time: 56 vs 65 s and 78 vs 115 s. Input tokens: +6% and -12%. Two of 39 Codex runs with the skill wrote no tests.

[Full report](benchmarks/results/v2/report.md) · [result of every run](benchmarks/results/v2/runs.jsonl) · [review of side findings](benchmarks/results/v2/findings-review.md) · [method and limitations](benchmarks/README.md)

Raw agent logs are not published.

## Earlier results

[Results of v0.1](benchmarks/v0.1.md): the skill did not improve any measured result, and it cost more tokens and time.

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
