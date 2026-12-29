package health

import (
	"context"
	"log/slog"
	"net/http"
	"sync"
	"sync/atomic"
	"time"
)

type Check struct {
	Name string
	Run  func(context.Context) error
}

func Handler(timeout time.Duration, logger *slog.Logger, checks ...Check) http.HandlerFunc {
	return func(w http.ResponseWriter, r *http.Request) {
		ctx, cancel := context.WithTimeout(r.Context(), timeout)
		defer cancel()

		var failed atomic.Bool
		var group sync.WaitGroup
		for _, check := range checks {
			group.Add(1)
			go func(check Check) {
				defer group.Done()
				if err := check.Run(ctx); err != nil {
					failed.Store(true)
					logger.ErrorContext(ctx, "health check failed", "check", check.Name, "error", err)
				}
			}(check)
		}
		group.Wait()

		if failed.Load() {
			w.WriteHeader(http.StatusServiceUnavailable)
			return
		}
		w.WriteHeader(http.StatusOK)
	}
}
