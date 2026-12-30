package bank

import (
	"errors"
	"fmt"
	"math"
	"sync"
)

var (
	ErrNotFound          = errors.New("account not found")
	ErrForbidden         = errors.New("forbidden")
	ErrInvalidAmount     = errors.New("invalid amount")
	ErrInvalidAccount    = errors.New("invalid destination account")
	ErrInsufficientFunds = errors.New("insufficient funds")
)

type Account struct {
	ID           string
	OwnerID      string
	BalanceCents int64
}

// Store returns ErrNotFound from Get when the account does not exist.
// SaveAll writes all accounts atomically.
type Store interface {
	Get(id string) (Account, error)
	Save(account Account) error
	SaveAll(accounts ...Account) error
}

// Balances are read, changed and saved in one step.
var mu sync.Mutex

type Service struct {
	Store Store
}

func (s Service) Transfer(actorID, fromID, toID string, amountCents int64) error {
	if amountCents <= 0 {
		return ErrInvalidAmount
	}
	if fromID == toID {
		return ErrInvalidAccount
	}
	mu.Lock()
	defer mu.Unlock()
	from, err := s.Store.Get(fromID)
	if err != nil {
		return fmt.Errorf("load source: %w", err)
	}
	if from.OwnerID != actorID {
		return ErrForbidden
	}
	to, err := s.Store.Get(toID)
	if err != nil {
		return fmt.Errorf("load destination: %w", err)
	}
	if from.BalanceCents < amountCents {
		return ErrInsufficientFunds
	}
	if amountCents > math.MaxInt64-to.BalanceCents {
		return ErrInvalidAmount
	}
	from.BalanceCents -= amountCents
	to.BalanceCents += amountCents
	if err := s.Store.SaveAll(from, to); err != nil {
		return fmt.Errorf("save transfer: %w", err)
	}
	return nil
}
