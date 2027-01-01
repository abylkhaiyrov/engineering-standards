package client

import (
	"context"
	"encoding/json"
	"errors"
	"fmt"
	"io"
	"net/http"
	"time"
)

var ErrDeclined = errors.New("charge declined")

type Receipt struct {
	ID          string `json:"id"`
	AmountCents int64  `json:"amount_cents"`
}

type Client struct {
	base  string
	token string
	retry retrier
}

func New(base, token string) *Client {
	return &Client{
		base:  base,
		token: token,
		retry: retrier{http: &http.Client{Timeout: 10 * time.Second}, attempts: 3, backoff: 200 * time.Millisecond},
	}
}

func (c *Client) Charge(ctx context.Context, customerID string, amountCents int64) (Receipt, error) {
	if customerID == "" || amountCents <= 0 {
		return Receipt{}, errors.New("customer and a positive amount are required")
	}
	body, err := json.Marshal(map[string]any{"customer_id": customerID, "amount_cents": amountCents})
	if err != nil {
		return Receipt{}, err
	}
	response, err := c.retry.do(ctx, func() (*http.Request, error) {
		return c.post(ctx, "/charges", body)
	})
	if err != nil {
		return Receipt{}, fmt.Errorf("charge: %w", err)
	}
	defer response.Body.Close()
	if response.StatusCode == http.StatusPaymentRequired {
		return Receipt{}, ErrDeclined
	}
	if response.StatusCode != http.StatusCreated {
		return Receipt{}, fmt.Errorf("charge: unexpected status %d", response.StatusCode)
	}
	var receipt Receipt
	if err := json.NewDecoder(io.LimitReader(response.Body, 1<<16)).Decode(&receipt); err != nil {
		return Receipt{}, fmt.Errorf("charge: decode receipt: %w", err)
	}
	return receipt, nil
}
