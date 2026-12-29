# Architecture

## Before changing structure

- Find the existing layers, module boundaries and dependency direction. Follow them.
- Look for existing code that already solves the problem before adding more.

## Boundaries

- Dependencies point toward business logic, not away from it.
- Transport (HTTP, CLI, queue handlers) parses, validates and maps. It holds no business rules.
- UI renders state and sends intent. Persistence stores and loads.
- Modules talk through public interfaces, not each other's internals or tables.
- No cyclic dependencies.

## Design

- One reason to change per module.
- Add an interface or abstraction only for a real need: a second implementation, a test seam at an external boundary, or an isolated volatile dependency.
- Remove duplication of knowledge, not code that only looks alike.
- Keep state ownership explicit: one writer per piece of data.

## Changes with wide impact

- New dependency: confirm it exists, is maintained, has an acceptable license and no known critical vulnerability.
- Breaking a public contract needs a migration path and the user's approval.
- Record a decision that is costly to reverse, using the project's format.

## End-to-end

A flow that enters through a public entry point, crosses every affected layer and is observed from outside.
