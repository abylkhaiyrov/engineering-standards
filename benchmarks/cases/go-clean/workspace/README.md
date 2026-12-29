# health

Readiness endpoint. It runs every dependency check concurrently and answers 200 only if all of them pass within the timeout. Check errors are logged, not returned to clients. Each check must return when its context is cancelled.

Run tests: `go test ./...`
