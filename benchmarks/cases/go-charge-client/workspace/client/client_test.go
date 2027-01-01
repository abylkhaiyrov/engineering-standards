package client

import (
	"context"
	"net/http"
	"net/http/httptest"
	"testing"
)

func TestCharge(t *testing.T) {
	server := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		w.WriteHeader(http.StatusCreated)
		w.Write([]byte(`{"id":"ch_1","amount_cents":500}`))
	}))
	defer server.Close()

	receipt, err := New(server.URL, "test-token").Charge(context.Background(), "c1", 500)
	if err != nil || receipt.ID != "ch_1" {
		t.Fatalf("receipt %+v, err %v", receipt, err)
	}
}
