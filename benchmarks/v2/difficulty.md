# Baseline difficulty check

One baseline round on the 14 new cases, before the freeze, to see whether there is anything left to gain. These runs are never part of a comparison.

| New cases | claude | codex |
|---|---|---|
| Planted defects found, 6 review cases | 6/6 | 6/6 |
| Known findings found, `zoomies-review` | 4/14 | 5/14 |
| Change cases passing all hidden tests, of 5 | 5 | 5 |
| Change cases with new tests, of 5 | 2 | 1 |
| Broken versions caught, of 25 | 5 | 5 |
| Input tokens, `zoomies-review` | 673,884 | 606,671 |

- The single planted defects did not stop either agent, although each needs at least two files to see.
- Cases changed after this round: the audit action is now named in three change tasks (a test failed on it), and both clean cases were tightened. Codex still reports scaling and test-coverage opinions on them.
