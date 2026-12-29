package tickets

import (
	"errors"
	"net/http"
	"strconv"
)

func ReserveHandler(inventory *Inventory) http.HandlerFunc {
	return func(w http.ResponseWriter, r *http.Request) {
		seats, err := strconv.Atoi(r.FormValue("seats"))
		if err != nil || seats <= 0 {
			http.Error(w, "invalid seats", http.StatusBadRequest)
			return
		}
		err = inventory.Reserve(r.FormValue("event"), seats)
		switch {
		case errors.Is(err, ErrSoldOut):
			http.Error(w, "sold out", http.StatusConflict)
		case err != nil:
			http.Error(w, "internal error", http.StatusInternalServerError)
		default:
			w.WriteHeader(http.StatusNoContent)
		}
	}
}
