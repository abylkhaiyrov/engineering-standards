# rooms

Tracks who is in which chat room. One `Registry` is shared by all connection goroutines and is safe for concurrent use. `Hub` renders the member list and fans messages out.

Run tests: `go test ./...`
