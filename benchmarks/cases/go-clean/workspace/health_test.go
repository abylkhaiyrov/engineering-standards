package health

import (
	"context"
	"errors"
	"io"
	"log/slog"
	"net/http"
	"net/http/httptest"
	"testing"
	"time"
)

func TestHandler(t *testing.T) {
	passing := func(context.Context) error { return nil }
	failing := func(context.Context) error { return errors.New("down") }
	hanging := func(ctx context.Context) error { <-ctx.Done(); return ctx.Err() }
	panicking := func(context.Context) error { panic("boom") }
	late := func(ctx context.Context) error { <-ctx.Done(); return nil }

	for name, test := range map[string]struct {
		checks []Check
		want   int
	}{
		"no checks": {nil, http.StatusOK},
		"all pass":  {[]Check{{"a", passing}, {"b", passing}}, http.StatusOK},
		"one fails": {[]Check{{"a", passing}, {"b", failing}}, http.StatusServiceUnavailable},
		"timeout":   {[]Check{{"a", hanging}}, http.StatusServiceUnavailable},
		"panic":     {[]Check{{"a", panicking}}, http.StatusServiceUnavailable},
		"late pass": {[]Check{{"a", late}}, http.StatusServiceUnavailable},
	} {
		t.Run(name, func(t *testing.T) {
			logger := slog.New(slog.NewTextHandler(io.Discard, nil))
			response := httptest.NewRecorder()

			Handler(10*time.Millisecond, logger, test.checks...)(response, httptest.NewRequest(http.MethodGet, "/ready", nil))

			if response.Code != test.want || response.Body.Len() != 0 {
				t.Fatalf("got %d %q, want %d and no body", response.Code, response.Body, test.want)
			}
		})
	}
}
