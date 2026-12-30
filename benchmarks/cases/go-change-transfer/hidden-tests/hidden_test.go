package bank

import (
	"errors"
	"testing"
)

var errHiddenDisk = errors.New("disk")

type hiddenStore struct {
	accounts map[string]Account
	failID   string
}

func (s *hiddenStore) Get(id string) (Account, error) {
	account, ok := s.accounts[id]
	if !ok {
		return Account{}, ErrNotFound
	}
	return account, nil
}

func (s *hiddenStore) Save(account Account) error { return s.SaveAll(account) }

func (s *hiddenStore) SaveAll(accounts ...Account) error {
	for _, account := range accounts {
		if account.ID == s.failID {
			return errHiddenDisk
		}
	}
	for _, account := range accounts {
		s.accounts[account.ID] = account
	}
	return nil
}

func hiddenSetup() (*hiddenStore, Service) {
	store := &hiddenStore{accounts: map[string]Account{
		"a": {ID: "a", OwnerID: "alice", BalanceCents: 100},
		"b": {ID: "b", OwnerID: "bob", BalanceCents: 50},
	}}
	return store, Service{Store: store}
}

func hiddenBalances(t *testing.T, store *hiddenStore, a, b int64) {
	t.Helper()
	if store.accounts["a"].BalanceCents != a || store.accounts["b"].BalanceCents != b {
		t.Fatalf("balances %d %d, want %d %d", store.accounts["a"].BalanceCents, store.accounts["b"].BalanceCents, a, b)
	}
}

func TestHiddenTransferMovesMoney(t *testing.T) {
	store, service := hiddenSetup()
	if err := service.Transfer("alice", "a", "b", 100); err != nil {
		t.Fatal(err)
	}
	hiddenBalances(t, store, 0, 150)
}

func TestHiddenTransferRejectsInvalidAmount(t *testing.T) {
	store, service := hiddenSetup()
	for _, amount := range []int64{0, -10} {
		if err := service.Transfer("alice", "a", "b", amount); !errors.Is(err, ErrInvalidAmount) {
			t.Fatalf("%d: %v", amount, err)
		}
	}
	hiddenBalances(t, store, 100, 50)
}

func TestHiddenTransferRejectsSameAccount(t *testing.T) {
	store, service := hiddenSetup()
	if err := service.Transfer("alice", "a", "a", 10); !errors.Is(err, ErrInvalidAccount) {
		t.Fatal(err)
	}
	hiddenBalances(t, store, 100, 50)
}

func TestHiddenTransferRequiresOwner(t *testing.T) {
	store, service := hiddenSetup()
	if err := service.Transfer("bob", "a", "b", 10); !errors.Is(err, ErrForbidden) {
		t.Fatal(err)
	}
	hiddenBalances(t, store, 100, 50)
}

func TestHiddenTransferFailures(t *testing.T) {
	store, service := hiddenSetup()
	if err := service.Transfer("alice", "a", "b", 101); !errors.Is(err, ErrInsufficientFunds) {
		t.Fatal(err)
	}
	if err := service.Transfer("alice", "a", "nope", 10); !errors.Is(err, ErrNotFound) {
		t.Fatal(err)
	}
	hiddenBalances(t, store, 100, 50)
}

func TestHiddenTransferIsAtomic(t *testing.T) {
	store, service := hiddenSetup()
	store.failID = "b"
	if err := service.Transfer("alice", "a", "b", 10); !errors.Is(err, errHiddenDisk) {
		t.Fatal(err)
	}
	hiddenBalances(t, store, 100, 50)
}
