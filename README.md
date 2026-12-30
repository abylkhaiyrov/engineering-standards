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

## Results (v0.1)

These numbers are for v0.1. The skill in this branch is v0.2, which has no published results yet.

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
