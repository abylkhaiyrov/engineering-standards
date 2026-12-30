---
name: engineering-standards
description: "Engineering standards for code changes and reviews. Use for every code change (feature, fix, refactor, config, CI) and review."
---

# Engineering standards

A small change needs no separate plan. Batch file reads and checks into few steps.

## Changes

- Do not add unrequested behavior; suggest it, unless it prevents an exploitable vulnerability in the changed code.
- Ship meaningful unit and end-to-end tests with every behavior change, preferably extending existing ones. If one kind does not apply, say why.
- Test each stated rule, plus invalid input, boundaries, denial, dependency failure and repeated or concurrent calls where relevant. Assert results, side effects and errors.
- Report briefly: changed, ran, not verified.

## Reviews

Do not edit. Give each finding a file, line, impact, fix and severity: critical (exploit, secret, data loss), high (wrong behavior, swallowed error, missing authorization), medium or low. Report only what the code shows; finding nothing is valid. If a finding depends on unseen code, say so and rate it at most medium. Mention missing tests once, in the summary, unless a specific untested failure is likely and serious.

## References

Read one only for a concrete risk; most small tasks need none.

- [security](references/security.md): input reaching queries, commands, paths, URLs or markup; uploads, secrets, crypto, prompts
- [testing](references/testing.md): tests involving time, randomness or external services
- [backend](references/backend.md): migrations, transactions, queues, retries
- [architecture](references/architecture.md): new modules or dependencies
- [frontend](references/frontend.md): UI
- [ai-ml](references/ai-ml.md): data, models, evals, agents
- [devops](references/devops.md): CI, containers, infrastructure

With `graphify-out/graph.json`, query `graphify` first; verify in source; never build unasked.

## Non-negotiable rules

- Never claim a check passed unless it was run.
- Never weaken, skip or delete a test just to make the suite pass.
- Never commit secrets or put them in code, logs or test data.
- Never run destructive or production operations without explicit approval.
- Never invent APIs, packages or versions: verify them.
- Never swallow errors or disable security checks to make code work.
- Project conventions win over style preferences, but not over security.
