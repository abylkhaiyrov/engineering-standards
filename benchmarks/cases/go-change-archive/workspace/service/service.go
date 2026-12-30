package service

import (
	"errors"
	"fmt"
	"time"

	"projects/store"
)

var (
	ErrForbidden = errors.New("forbidden")
	ErrBusy      = errors.New("project has running jobs")
)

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
