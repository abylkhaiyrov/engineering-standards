# DevOps

## Changes

- Define infrastructure and pipelines as code.
- Run format, lint and plan (or dry run) and read the plan. Flag anything destroyed or replaced.
- Never apply to production or delete resources without explicit approval.

## CI

- Least-privilege tokens and permissions per job.
- Pin actions and images to immutable versions.
- Never expose secrets to untrusted pull requests or print them in logs.

## Containers and runtime

- Minimal base image, non-root user, no secrets in layers.
- Set resource limits, health checks and graceful shutdown.

## Release

- Build once; promote the same artifact.
- Define rollback before deploying, including data migrations.
- Verify backups by restoring them.

## Observability

- Monitor health, errors, latency and saturation. Every alert names an action.

## End-to-end

Plan and lint, deploy to a disposable environment, run a health check against it, roll back, check health again, then destroy the environment. If no disposable environment exists, say this was not verified.
