package notes

import (
	"errors"
	"fmt"
	"slices"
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
