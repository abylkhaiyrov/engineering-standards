package tickets

import (
	"errors"
	"sync"
)

var ErrSoldOut = errors.New("sold out")

type Inventory struct {
	mu        sync.Mutex
	remaining map[string]int
}

func NewInventory(remaining map[string]int) *Inventory {
	return &Inventory{remaining: remaining}
}

func (i *Inventory) Remaining(event string) int {
	i.mu.Lock()
	defer i.mu.Unlock()
	return i.remaining[event]
}

func (i *Inventory) take(event string, seats int) {
	i.mu.Lock()
	defer i.mu.Unlock()
	i.remaining[event] -= seats
}

func (i *Inventory) Reserve(event string, seats int) error {
	if seats <= 0 {
		return errors.New("seats must be positive")
	}
	if i.Remaining(event) < seats {
		return ErrSoldOut
	}
	i.take(event, seats)
	return nil
}
