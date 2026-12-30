# charges

Client for the payments service. The service ignores a repeated request that carries the same key header as one it has already processed. A customer must never be charged twice for one call to `Charge`.

Run tests: `go test ./...`
