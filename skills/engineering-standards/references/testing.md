# Testing

## Required

- Every behavior change ships with unit tests and new or updated end-to-end tests for each affected flow.
- Add integration tests at real boundaries: database, queue, filesystem, external API.
- If a test type truly does not apply, such as a docs-only change, state why. Never skip silently.

## Cases

Cover where relevant: success, invalid input, boundaries, permission denial, dependency failure, timeout, duplicate or concurrent requests.

## Quality

- Assert observable behavior: results, state, side effects and exact error contracts.
- No tests for coverage numbers alone.
- No assertion-free or always-true tests.
- Never mock the unit under test. Mock only what crosses a boundary you do not control.
- Tests are deterministic and isolated: control time, randomness, network and shared state. No sleeps to wait for results.
- Use the project's existing test tools.

## Proving a test

- Bug: first write a test that fails because of the bug, then fix it.
- Critical logic: break the behavior deliberately, confirm the test fails, then restore the code.

## Failures

- A failing test means the code or the expectation is wrong. Find out which.
- Never weaken, skip or delete a test to get a green run. Change an expectation only when the required behavior changed, and say so.

## End-to-end

A test that drives a whole flow through its public entry point with real components and checks the outcome from outside. Replace only third-party services you cannot run.
