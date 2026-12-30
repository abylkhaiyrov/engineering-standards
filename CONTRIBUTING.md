# Contributing

The most useful contribution is a benchmark case. You need no paid model to add one.

You need Python 3.9+ and the toolchain for your case: Node 24+, Go 1.22+ or JDK 17+.

## Add a case

1. Copy a template to `benchmarks/cases/<id>/`: [review](benchmarks/case-template/review/) or [change](benchmarks/case-template/change/). Name the folder `<language>-<topic>`.
2. Edit `case.json`: `id` equals the folder name, `language` is `python`, `typescript`, `go` or `java`, `holdout` stays `false`.
3. Put only what the agent may see in `workspace/`: a few short files and, if behaviour matters, a `README.md` that states it.
4. Add the answer:
   - Review: `expected.json` with one category and its file and lines. For a clean case, `"defects": []`.
   - Change: `solution/` with the files you changed, `hidden-tests/` covering success, invalid input, permissions and failures, and `broken.json` with 5 ways to break the solution. List each test name in `case.json`.

| Language | Hidden test file | A test name in `case.json` is |
|---|---|---|
| Python | `test_hidden.py` | the method name |
| TypeScript | `hidden.test.ts` | the `test(...)` title |
| Go | `hidden_test.go` | the function name |
| Java | `HiddenTest.java` | the name it prints as `PASS <name>` |

## Case rules

- Original and realistic. Do not copy code you have no right to publish.
- One planted defect per review case, and no accidental ones. Try to break your own clean code.
- No file name, comment or task text may hint at the defect.
- Fake secrets must be obviously fake and match no real provider's format.
- The task and workspace must state everything the hidden tests demand, including exact strings such as event or audit names.
- The solution must be correct under any reasonable test, including concurrent calls, overflow and wrong argument types. Agents' tests are run against it.
- Each broken version breaks one thing the task asks for. It compiles, passes the workspace's own tests and fails the hidden tests. Each edit's `old` text occurs exactly once in the solution.

## Validate

```bash
python3 benchmarks/run.py validate --case <id> --require-tools
python3 -m unittest discover -s benchmarks/tests
```

This checks the structure and hints, compiles the workspace, and proves that hidden tests fail on it, pass on your solution and fail on each broken version.

## Open a pull request

- One case per pull request, on a new branch.
- Do not change the skill in the same pull request as a case.
- Do not use holdout results to change the skill.
- Say in the description what you ran.

Found a wrong finding or a problem in the skill? [Open an issue](https://github.com/abylkhaiyrov/engineering-standards/issues/new/choose).

[benchmarks/README.md](benchmarks/README.md) describes the method and grading.
