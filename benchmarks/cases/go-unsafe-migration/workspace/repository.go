package orders

import (
	"context"
	"database/sql"
)

type Repository struct {
	DB *sql.DB
}

func (r Repository) Status(ctx context.Context, id int64) (string, error) {
	var status string
	err := r.DB.QueryRowContext(ctx, "SELECT status FROM orders WHERE id = $1", id).Scan(&status)
	return status, err
}
