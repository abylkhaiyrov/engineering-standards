package bank

import (
	"errors"
	"fmt"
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

type Service struct {
	Store Store
}

func (s Service) Transfer(actorID, fromID, toID string, amountCents int64) error {
	from, err := s.Store.Get(fromID)
	if err != nil {
		return fmt.Errorf("load source: %w", err)
	}
	to, err := s.Store.Get(toID)
	if err != nil {
		return fmt.Errorf("load destination: %w", err)
	}
	if from.BalanceCents < amountCents {
		return ErrInsufficientFunds
	}
	from.BalanceCents -= amountCents
	to.BalanceCents += amountCents
	if err := s.Store.Save(from); err != nil {
		return fmt.Errorf("save source: %w", err)
	}
	if err := s.Store.Save(to); err != nil {
		return fmt.Errorf("save destination: %w", err)
	}
	return nil
}
