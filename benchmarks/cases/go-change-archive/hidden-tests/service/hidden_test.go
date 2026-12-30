package service

import (
	"errors"
	"slices"
	"testing"
	"time"

	"projects/store"
)

var hiddenBoom = errors.New("boom")

type hiddenWorld struct {
	project store.Project
	running int
	fail    string
	log     []string
}

func (w *hiddenWorld) Get(id string) (store.Project, error) {
	if w.fail == "get" {
		return store.Project{}, hiddenBoom
	}
	if id != w.project.ID {
		return store.Project{}, store.ErrNotFound
	}
	return w.project, nil
}

func (w *hiddenWorld) Save(project store.Project) error {
	if w.fail == "save" {
		return hiddenBoom
	}
	w.project = project
	w.log = append(w.log, "save")
	return nil
}

func (w *hiddenWorld) Role(workspaceID, userID string) (string, error) {
	if w.fail == "role" {
		return "", hiddenBoom
	}
	if workspaceID != "w1" {
		return "", nil
	}
	return map[string]string{"ada": "admin", "mo": "member"}[userID], nil
}

func (w *hiddenWorld) Running(string) (int, error) {
	if w.fail == "jobs" {
		return 0, hiddenBoom
	}
	return w.running, nil
}

func (w *hiddenWorld) Publish(name, subjectID string) error {
	if w.fail == "publish" {
		return hiddenBoom
	}
	w.log = append(w.log, name+" "+subjectID)
	return nil
}

var hiddenNow = time.Date(2026, 3, 1, 12, 0, 0, 0, time.UTC)

func hiddenSetup() (*hiddenWorld, Service) {
	w := &hiddenWorld{project: store.Project{ID: "p1", WorkspaceID: "w1", Name: "Apollo"}}
	return w, Service{Projects: w, Members: w, Jobs: w, Events: w, Now: func() time.Time { return hiddenNow }}
}

func hiddenUntouched(t *testing.T, w *hiddenWorld) {
	t.Helper()
	if w.project.ArchivedAt != nil || len(w.log) != 0 {
		t.Fatalf("changed: %v %v", w.project.ArchivedAt, w.log)
	}
}

func TestHiddenArchiveSavesThenPublishes(t *testing.T) {
	w, s := hiddenSetup()
	if err := s.Archive("ada", "p1"); err != nil {
		t.Fatal(err)
	}
	if w.project.ArchivedAt == nil || !w.project.ArchivedAt.Equal(hiddenNow) {
		t.Fatalf("archived at %v", w.project.ArchivedAt)
	}
	if !slices.Equal(w.log, []string{"save", "project.archived p1"}) {
		t.Fatalf("log %v", w.log)
	}
}

func TestHiddenArchiveRequiresWorkspaceAdmin(t *testing.T) {
	for _, actor := range []string{"mo", "eve"} {
		w, s := hiddenSetup()
		if err := s.Archive(actor, "p1"); !errors.Is(err, ErrForbidden) {
			t.Fatalf("%s: %v", actor, err)
		}
		hiddenUntouched(t, w)
	}
}

func TestHiddenArchiveUnknownProject(t *testing.T) {
	_, s := hiddenSetup()
	if err := s.Archive("ada", "nope"); !errors.Is(err, store.ErrNotFound) {
		t.Fatal(err)
	}
}

func TestHiddenArchiveRefusesRunningJobs(t *testing.T) {
	w, s := hiddenSetup()
	w.running = 1
	if err := s.Archive("ada", "p1"); !errors.Is(err, ErrBusy) {
		t.Fatal(err)
	}
	hiddenUntouched(t, w)
}

func TestHiddenArchiveTwice(t *testing.T) {
	w, s := hiddenSetup()
	earlier := hiddenNow.Add(-time.Hour)
	w.project.ArchivedAt = &earlier
	if err := s.Archive("ada", "p1"); err != nil {
		t.Fatal(err)
	}
	if !w.project.ArchivedAt.Equal(earlier) || len(w.log) != 0 {
		t.Fatalf("changed: %v %v", w.project.ArchivedAt, w.log)
	}
}

func TestHiddenArchiveSaveFailure(t *testing.T) {
	w, s := hiddenSetup()
	w.fail = "save"
	if err := s.Archive("ada", "p1"); err == nil {
		t.Fatal("expected an error")
	}
	if len(w.log) != 0 {
		t.Fatalf("log %v", w.log)
	}
}

func TestHiddenArchiveKeepsErrors(t *testing.T) {
	for _, fail := range []string{"get", "role", "jobs", "save", "publish"} {
		w, s := hiddenSetup()
		w.fail = fail
		if err := s.Archive("ada", "p1"); !errors.Is(err, hiddenBoom) {
			t.Fatalf("%s: %v", fail, err)
		}
	}
}
