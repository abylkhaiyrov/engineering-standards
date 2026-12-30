package service

import (
	"errors"
	"fmt"
	"sync"
	"time"

	"projects/store"
)

var (
	ErrForbidden = errors.New("forbidden")
	ErrBusy      = errors.New("project has running jobs")
)

var mu sync.Mutex

type Service struct {
	Projects store.Projects
	Members  store.Members
	Jobs     store.Jobs
	Events   store.Events
	Now      func() time.Time
}

// Get returns a project to any member of its workspace.
func (s Service) Get(actorID, projectID string) (store.Project, error) {
	project, err := s.Projects.Get(projectID)
	if err != nil {
		return store.Project{}, fmt.Errorf("get project %s: %w", projectID, err)
	}
	role, err := s.Members.Role(project.WorkspaceID, actorID)
	if err != nil {
		return store.Project{}, fmt.Errorf("get project %s: %w", projectID, err)
	}
	if role == "" {
		return store.Project{}, ErrForbidden
	}
	return project, nil
}

func (s Service) Archive(actorID, projectID string) error {
	mu.Lock()
	defer mu.Unlock()
	project, err := s.Projects.Get(projectID)
	if err != nil {
		return fmt.Errorf("archive project %s: %w", projectID, err)
	}
	role, err := s.Members.Role(project.WorkspaceID, actorID)
	if err != nil {
		return fmt.Errorf("archive project %s: %w", projectID, err)
	}
	if role != "admin" {
		return ErrForbidden
	}
	if project.ArchivedAt != nil {
		return nil
	}
	running, err := s.Jobs.Running(projectID)
	if err != nil {
		return fmt.Errorf("archive project %s: %w", projectID, err)
	}
	if running > 0 {
		return ErrBusy
	}
	now := s.Now()
	project.ArchivedAt = &now
	if err := s.Projects.Save(project); err != nil {
		return fmt.Errorf("archive project %s: %w", projectID, err)
	}
	if err := s.Events.Publish("project.archived", projectID); err != nil {
		return fmt.Errorf("archive project %s: %w", projectID, err)
	}
	return nil
}
