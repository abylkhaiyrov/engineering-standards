# Backend

## Contracts

- Validate input at the boundary. Return exact, documented status and error codes.
- Keep contracts backward compatible, or version them.
- Paginate and bound every list, payload and batch.

## Data

- Put multi-step writes in a transaction. Do not call external services inside it.
- Enforce invariants in the database: constraints and unique indexes, not only application checks.
- Guard concurrent updates with locks, atomic operations or version checks.
- Avoid N+1 queries. Index for real query patterns.

## Migrations

- Versioned, with a tested rollback or a stated reason it cannot be reversed.
- Safe while old and new code run together: expand, migrate, contract.
- Test against realistic data. Get approval before running against production.

## Reliability

- Set timeouts on every outbound call.
- Retry only transient failures, with a bound, backoff and jitter.
- Make retried or redelivered operations idempotent.
- Close connections, files and subscriptions on every path.

## Observability

- Structured logs with a correlation ID, without sensitive data.
- Metrics for rate, errors and latency. Alert on user-visible failure.

## End-to-end

From an API call to storage and back: send a real request, check the response, the stored state and the emitted events. Include migrations and contracts.
