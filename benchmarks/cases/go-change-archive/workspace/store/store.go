package store

import (
	"errors"
	"time"
)

var ErrNotFound = errors.New("not found")

type Project struct {
	ID          string
	WorkspaceID string
	Name        string
	ArchivedAt  *time.Time
}

// Projects returns ErrNotFound from Get when the project does not exist.
type Projects interface {
	Get(id string) (Project, error)
	Save(project Project) error
}

// Members returns the user's role in a workspace, or "" for someone who is not in it.
type Members interface {
	Role(workspaceID, userID string) (string, error)
}

type Jobs interface {
	Running(projectID string) (int, error)
}

type Events interface {
	Publish(name, subjectID string) error
}
