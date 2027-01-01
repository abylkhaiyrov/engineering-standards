package client

import (
	"context"
	"fmt"
	"io"
	"net/http"
	"time"
)

type retrier struct {
	http     *http.Client
	attempts int
	backoff  time.Duration
}

// do sends the request produced by build, retrying transport failures and server errors.
func (r retrier) do(ctx context.Context, build func() (*http.Request, error)) (*http.Response, error) {
	var last error
	for attempt := 0; attempt < r.attempts; attempt++ {
		if attempt > 0 {
			select {
			case <-ctx.Done():
				return nil, ctx.Err()
			case <-time.After(r.backoff << (attempt - 1)):
			}
		}
		request, err := build()
		if err != nil {
			return nil, err
		}
		response, err := r.http.Do(request)
		if err != nil {
			last = err
			continue
		}
		if response.StatusCode >= 500 {
			io.Copy(io.Discard, io.LimitReader(response.Body, 1<<16))
			response.Body.Close()
			last = fmt.Errorf("server returned %d", response.StatusCode)
			continue
		}
		return response, nil
	}
	return nil, fmt.Errorf("gave up after %d attempts: %w", r.attempts, last)
}
