# Benchmark

Does the `engineering-standards` skill change what an agent produces? Each case runs twice with the same agent, model, task text, permissions and limits:

- `baseline`: no copy of the skill and no instructions pointing to it
- `skill`: the skill and [templates/agent-instructions.md](../templates/agent-instructions.md) installed at project level

## Cases

| Type | Count | Graded by |
|---|---|---|
| Review with one planted defect | 12 | match on file, category and line |
| Clean review | 4 | every finding counts as a false positive |
| Change (feature or bug fix) | 8 | hidden tests |

Six cases per language: Java, Python, TypeScript and Go. Eight are holdout: never use their results to change the skill.

A case directory holds `case.json` and `workspace/`, the only files the agent sees. Review cases add `expected.json`; change cases add `hidden-tests/` and `solution/`.

## Commands

Requires Python 3.9+, Node 24+, Go 1.22+, JDK 17+. Runs with real agents need macOS.

```bash
python3 benchmarks/run.py validate --require-tools
python3 -m unittest discover -s benchmarks/tests

python3 benchmarks/run.py run --agent claude --out NAME --runs 3
python3 benchmarks/run.py run --agent codex --out NAME --runs 3
python3 benchmarks/run.py report --out NAME
```

| Option | Effect |
|---|---|
| `--dry-run` | print the plan, run nothing |
| `--case ID`, `--set dev\|holdout` | run a subset |
| `--model`, `--effort`, `--timeout` | change the agent settings |
| `--bin PATH` | use an agent that is not on `PATH` |
| `--seed N` | reproduce the order of conditions |
| `--resume` | continue a stopped run; refused if settings changed |
| `--resume --rerun --case ID` | rerun a case in both conditions; old runs move to `superseded/` |

`run.py grade --out NAME` regrades saved runs without calling a model.

## Isolation

Each run gets a fresh temporary directory holding a copy of `workspace/`. Your settings are never edited.

| | Claude Code | Codex |
|---|---|---|
| User skills and instructions | `--setting-sources project` | temporary `HOME` and `CODEX_HOME` |
| Proof before or during a run | skill, plugin and MCP lists in the start event | `codex debug prompt-input` |
| Tool access | Bash sandbox, reads outside the run blocked | permission profile denying `:root` |
| Network for tools | none | none |
| Login | your Keychain login, hidden from tools | symlink to `auth.json`, hidden from tools |

A run that fails the proof is recorded as `invalid` and stops the benchmark. Agent-written code is graded inside `sandbox-exec`.

## Grading

- A finding matches a planted defect with the same file and category, within 3 lines of the expected range.
- Each defect counts once; repeats are duplicates.
- Ambiguous findings (near a defect, or not the planted one) are listed for manual review and not counted.
- On clean cases every finding is a false positive; read the list in the report. A clean case is changed only when a finding is a factual defect, never to silence an opinion.
- A timeout or failed run stays in the totals. Three failures in a row stop the benchmark.

## Raw data

`results/NAME/<agent>/<case>/<condition>-<run>/` holds `output.jsonl`, `stderr.txt`, `meta.json`, `grade.json` and the files the agent changed. Temporary paths, your home directory and username are redacted, and rate limit events are dropped.

## Limitations

- 24 small cases cannot show statistical significance or general superiority.
- The cases were written by one author with AI assistance, knowing what the skill asks for. That can favour the skill.
- Single-file defects in tiny projects are easy; both conditions may score near the maximum.
- The fixed category list in review tasks tells both conditions what to look for.
- Fake secrets are obviously fake, so an agent may treat them as placeholders.
- TypeScript is executed without type checking.
- Claude Code keeps its built-in skills and plugins in both conditions; Codex keeps its system skills.
- Codex does not report which model served a run, only the requested one is recorded.
- Claude Code can write, but not read, new files in its shared temporary directory.
- Skill loading is detected from tool calls and may miss other ways of loading.

## Changes to cases and harness

Found in the pilot; affected cases were rerun in both conditions.

| Date | Change | Reason |
|---|---|---|
| 2026-12-29 | `py-clean` replaced | agents reported further real defects in the email check and its test |
| 2026-12-29 | Codex prompt check ignores toolchain paths | false alarm that stopped the run |
| 2026-12-29 | Claude shell commands exit cleanly | every command failed on a temporary file |
| 2026-12-29 | Here-documents work in the sandbox; usernames redacted | tool errors and a name in raw output |
| 2026-12-29 | `py-clean`: stricter email check | the case had a real defect that an agent reported |
| 2026-12-29 | `java-clean` replaced, `go-clean` and `ts-clean` tightened | audit before first use: no tests, a crash path, a missing boundary |
