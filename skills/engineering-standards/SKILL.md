---
name: engineering-standards
description: "Engineering standards for writing and reviewing code: architecture, clean code, security, testing and verification. Use for every code change (feature, bug fix, refactor, configuration, migration, CI) and every code review. Skip for questions that need no code change or review."
---

# Engineering standards

Two modes:

- **Change mode**: follow the five steps below.
- **Review mode** (asked to review, audit or check code): do not edit. See [Review mode](#review-mode).

## References

Read only the files that match the task. Read them before planning or reviewing.

| Read | When the task touches |
|---|---|
| [security.md](references/security.md) | external input, auth, data access, files, network calls, secrets, dependencies, logging, LLM features; every review |
| [testing.md](references/testing.md) | any behavior change or test; every review |
| [architecture.md](references/architecture.md) | new modules, moved code, new dependencies, cross-layer changes, design decisions |
| [backend.md](references/backend.md) | APIs, services, jobs, queues, databases, migrations |
| [frontend.md](references/frontend.md) | UI, client state, styling, browser code |
| [ai-ml.md](references/ai-ml.md) | datasets, training, inference, prompts, agents, evals |
| [devops.md](references/devops.md) | CI/CD, containers, infrastructure, deployment, monitoring |

## 1. Understand

Before editing, read the project instructions, architecture, conventions and existing tests.

- If `graphify-out/graph.json` exists and the `graphify` CLI is available, start with `graphify query "<question>"` and `graphify-out/GRAPH_REPORT.md`. Confirm the answer in source: the graph may be stale.
- If graphify is unavailable, explore normally. Never install it or build a graph without asking.

## 2. Plan

State the affected modules, the risks and the tests. Ask only if ambiguity changes the result.

## 3. Implement

Make the smallest complete change, together with its tests.

## 4. Verify

Run the project's formatter, linter, type checker, build and tests. Use the project's own commands. Fix failures you caused; report failures you did not cause.

## 5. Report

State:

- what changed
- what was run, with real results
- what was not verified, and why

## Review mode

Do not edit files. Do step 1 first, then report findings ordered by severity:

- **Critical**: exploitable vulnerability, exposed secret, data loss
- **High**: wrong behavior, swallowed error, missing authorization, missing test for critical logic
- **Medium**: weak or meaningless test, design problem that will cause defects
- **Low**: readability, dead code, comments that narrate code

Each finding has a file, a line, the impact and a fix.

If a finding depends on something the code does not show, such as a schema, caller or configuration, state the assumption and rate it no higher than Medium.

Report only what the code shows. Do not invent findings. If there are none, say so. State what was not reviewed or run.

## Non-negotiable rules

- Never claim a check passed unless it was run.
- Never weaken, skip or delete a test just to make the suite pass.
- Never commit secrets or put them in code, logs or test data.
- Never run destructive or production operations without explicit approval.
- Never invent APIs, packages or versions: verify them.
- Never swallow errors or disable security checks to make code work.
- Project conventions win over style preferences, but not over security.

## Code and architecture

- Apply SOLID, clean code, DRY, KISS and YAGNI pragmatically. No abstraction without a real need.
- Respect existing layers and dependency direction. Keep business logic out of transport, UI and persistence.
- Use clear names, focused functions and explicit error handling. No dead code, no unrelated refactoring.
- Handle timeouts, bounded retries, idempotency, transactions, concurrency and resource cleanup where relevant.
- Comments explain only a non-obvious "why". Never narrate the code.
- Use TODO only for real deferred work, with a reason and an issue link or removal condition.

## Security

Treat all external input as untrusted. Details: [security.md](references/security.md).

## Testing

Every behavior change ships with unit tests and new or updated end-to-end tests for each affected flow. If a test type truly does not apply, state why. Details: [testing.md](references/testing.md).
