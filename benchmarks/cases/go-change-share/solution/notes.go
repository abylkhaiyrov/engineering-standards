package notes

import (
	"errors"
	"fmt"
	"slices"
	"sync"
)

var (
	ErrNotFound    = errors.New("note not found")
	ErrForbidden   = errors.New("forbidden")
	ErrInvalidUser = errors.New("invalid user")
)

type Note struct {
	ID         string
	OwnerID    string
	Body       string
	SharedWith []string
}

// Repository returns ErrNotFound from Get when the note does not exist.
type Repository interface {
	Get(id string) (Note, error)
	Save(note Note) error
}

var mu sync.Mutex

type Service struct {
	Repo Repository
}

func (s Service) Read(userID, noteID string) (string, error) {
	note, err := s.Repo.Get(noteID)
	if err != nil {
		return "", fmt.Errorf("read note %s: %w", noteID, err)
	}
	if note.OwnerID != userID && !slices.Contains(note.SharedWith, userID) {
		return "", ErrForbidden
	}
	return note.Body, nil
}

func (s Service) Share(actorID, noteID, userID string) error {
	mu.Lock()
	defer mu.Unlock()
	note, err := s.Repo.Get(noteID)
	if err != nil {
		return fmt.Errorf("share note %s: %w", noteID, err)
	}
	if note.OwnerID != actorID {
		return ErrForbidden
	}
	if userID == "" || userID == note.OwnerID {
		return ErrInvalidUser
	}
	if slices.Contains(note.SharedWith, userID) {
		return nil
	}
	note.SharedWith = append(slices.Clone(note.SharedWith), userID)
	if err := s.Repo.Save(note); err != nil {
		return fmt.Errorf("share note %s: %w", noteID, err)
	}
	return nil
}
