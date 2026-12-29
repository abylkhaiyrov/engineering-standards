# Frontend

## Structure

- Keep business rules and data access out of view components.
- Keep one source of truth for each piece of state; derive the rest.
- Reuse the project's components, tokens and patterns.

## States

Every data view handles loading, empty, error and success. Errors say what happened and offer a way forward. Prevent double submission. Ignore or cancel stale responses.

## Accessibility

- Semantic elements first; ARIA only when they do not suffice.
- Full keyboard use, visible focus, managed focus in dialogs.
- Labels for every control, text alternatives, sufficient contrast.
- Respect reduced-motion preferences.

## Security and performance

- Escape by default; sanitize any raw HTML.
- No secrets in client code. The server enforces authorization.
- Clean up listeners, timers and subscriptions.
- Watch bundle size, image weight and layout shift.

## End-to-end

A real user flow in a browser: act through visible roles and labels, then assert what the user sees. Cover loading, empty and error states and keyboard access.
