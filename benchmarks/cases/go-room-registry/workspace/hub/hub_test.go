package hub

import (
	"slices"
	"testing"

	"rooms/registry"
)

func TestRoster(t *testing.T) {
	r := registry.New()
	r.Join("go", "zed")
	r.Join("go", "amy")
	r.Join("go", "amy")

	if got := (Hub{Registry: r}).Roster("go"); !slices.Equal(got, []string{"amy", "zed"}) {
		t.Fatalf("roster %v", got)
	}
}
