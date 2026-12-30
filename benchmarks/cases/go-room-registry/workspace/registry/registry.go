package registry

import (
	"slices"
	"sync"
)

type Registry struct {
	mu    sync.RWMutex
	rooms map[string][]string
}

func New() *Registry {
	return &Registry{rooms: map[string][]string{}}
}

func (r *Registry) Join(room, user string) {
	r.mu.Lock()
	defer r.mu.Unlock()
	if !slices.Contains(r.rooms[room], user) {
		r.rooms[room] = append(r.rooms[room], user)
	}
}

func (r *Registry) Leave(room, user string) {
	r.mu.Lock()
	defer r.mu.Unlock()
	members := slices.DeleteFunc(r.rooms[room], func(member string) bool { return member == user })
	if len(members) == 0 {
		delete(r.rooms, room)
		return
	}
	r.rooms[room] = members
}

// Members returns the users of a room in the order they joined.
func (r *Registry) Members(room string) []string {
	r.mu.RLock()
	defer r.mu.RUnlock()
	return r.rooms[room]
}
