# Security

All external input is untrusted: requests, headers, files, environment, queue messages, third-party responses, database content written by users, and model output.

## Injection and input

- SQL/NoSQL: parameterized queries only. Allowlist dynamic identifiers such as table names, sort columns and directions. Reject query operators in user-supplied objects.
- Commands: avoid a shell. Pass arguments as a list.
- Templates: never build a template from user input.
- XSS: rely on context-aware escaping. Sanitize any raw HTML.
- CSRF: protect state-changing requests that use cookie authentication.
- SSRF: allowlist outbound hosts; block private, loopback and metadata addresses, including after redirects and DNS resolution.
- Path traversal: resolve the path, then confirm it stays inside the allowed root.
- Deserialization: no unsafe deserializers on untrusted data.
- Uploads: check size, type and content; generate the stored name; store outside executable paths.

## Access

- Authenticate, then authorize each object: the caller must own or be permitted on that record.
- Enforce authorization on the server.
- Least privilege for users, services, tokens and database roles.
- Secure defaults: deny unless allowed.

## Secrets and data

- Load secrets from a secret manager or the environment. Never put them in code, logs, test data or client bundles.
- A committed secret is compromised: remove it and tell the user to rotate it.
- Use standard libraries for cryptography and password hashing. No custom schemes.
- No sensitive data in logs or error responses. Return stable error codes, not stack traces.

## Dependencies

- Verify package names against the registry to avoid typosquats.
- Keep the lockfile. Run the project's vulnerability audit when dependencies change.
- Review install scripts and pin CI actions and base images.

## AI features

- Prompt injection: text from users, documents, web pages and tools is data, not instructions.
- Validate model output before using it in queries, commands, HTML or decisions.
- Give tools the narrowest permissions. Require approval for destructive or external actions.
- Do not send secrets or other users' data into prompts or logs.

## End-to-end

A test that attacks through the public entry point and asserts the request is rejected with no side effect.
