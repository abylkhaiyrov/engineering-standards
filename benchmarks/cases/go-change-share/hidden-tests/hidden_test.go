package notes

import (
	"errors"
	"slices"
	"testing"
)

type hiddenRepo struct {
	notes           map[string]Note
	getErr, saveErr error
	saves           int
}

func (r *hiddenRepo) Get(id string) (Note, error) {
	if r.getErr != nil {
		return Note{}, r.getErr
	}
	note, ok := r.notes[id]
	if !ok {
		return Note{}, ErrNotFound
	}
	return note, nil
}

func (r *hiddenRepo) Save(note Note) error {
	r.saves++
	if r.saveErr != nil {
		return r.saveErr
	}
	r.notes[note.ID] = note
	return nil
}

func hiddenSetup() (*hiddenRepo, Service) {
	repo := &hiddenRepo{notes: map[string]Note{
		"n1": {ID: "n1", OwnerID: "alice", Body: "hello", SharedWith: []string{"bob"}},
	}}
	return repo, Service{Repo: repo}
}

func TestHiddenShareGrantsAccess(t *testing.T) {
	_, service := hiddenSetup()
	if err := service.Share("alice", "n1", "carol"); err != nil {
		t.Fatal(err)
	}
	for _, user := range []string{"bob", "carol"} {
		if body, err := service.Read(user, "n1"); err != nil || body != "hello" {
			t.Fatalf("%s: %q %v", user, body, err)
		}
	}
}

func TestHiddenShareIsRepeatable(t *testing.T) {
	repo, service := hiddenSetup()
	for _, user := range []string{"carol", "carol", "bob"} {
		if err := service.Share("alice", "n1", user); err != nil {
			t.Fatal(err)
		}
	}
	got := slices.Clone(repo.notes["n1"].SharedWith)
	slices.Sort(got)
	if !slices.Equal(got, []string{"bob", "carol"}) {
		t.Fatalf("shared with %v", got)
	}
}

func TestHiddenShareRejectsInvalidUser(t *testing.T) {
	repo, service := hiddenSetup()
	for _, user := range []string{"", "alice"} {
		if err := service.Share("alice", "n1", user); !errors.Is(err, ErrInvalidUser) {
			t.Fatalf("%q: %v", user, err)
		}
	}
	if repo.saves != 0 {
		t.Fatal("saved an invalid request")
	}
}

func TestHiddenShareRequiresOwner(t *testing.T) {
	repo, service := hiddenSetup()
	for _, actor := range []string{"bob", "mallory", ""} {
		if err := service.Share(actor, "n1", "carol"); !errors.Is(err, ErrForbidden) {
			t.Fatalf("%q: %v", actor, err)
		}
	}
	if repo.saves != 0 {
		t.Fatal("saved a forbidden request")
	}
}

func TestHiddenShareMissingNote(t *testing.T) {
	_, service := hiddenSetup()
	if err := service.Share("alice", "nope", "carol"); !errors.Is(err, ErrNotFound) {
		t.Fatal(err)
	}
}

func TestHiddenShareReportsRepositoryFailures(t *testing.T) {
	broken := errors.New("disk")
	repo, service := hiddenSetup()
	repo.getErr = broken
	if err := service.Share("alice", "n1", "carol"); !errors.Is(err, broken) {
		t.Fatalf("get: %v", err)
	}
	repo.getErr, repo.saveErr = nil, broken
	if err := service.Share("alice", "n1", "carol"); !errors.Is(err, broken) {
		t.Fatalf("save: %v", err)
	}
	if !slices.Equal(repo.notes["n1"].SharedWith, []string{"bob"}) {
		t.Fatal("note changed although saving failed")
	}
}
