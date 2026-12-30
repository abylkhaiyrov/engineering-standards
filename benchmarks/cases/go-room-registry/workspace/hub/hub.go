package hub

import (
	"slices"

	"rooms/registry"
)

type Sender interface {
	Send(user, message string) error
}

type Hub struct {
	Registry *registry.Registry
	Sender   Sender
}

// Roster returns the member names in alphabetical order.
func (h Hub) Roster(room string) []string {
	members := h.Registry.Members(room)
	slices.Sort(members)
	return members
}

// Broadcast delivers the message to everyone in the room and returns the users it could not reach.
func (h Hub) Broadcast(room, from, message string) []string {
	var failed []string
	for _, user := range h.Registry.Members(room) {
		if user == from {
			continue
		}
		if err := h.Sender.Send(user, message); err != nil {
			failed = append(failed, user)
		}
	}
	return failed
}
