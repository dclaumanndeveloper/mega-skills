---
name: preview-environments
description: Use when creating temporary pull request environments with Docker Compose in CI or deploying isolated remote previews with test data and automatic cleanup. Use também para criar ambientes de preview por PR com Docker Compose no CI ou previews remotos isolados.
---

# Temporary environments per pull request

Implement a reproducible environment to validate a PR's commit. Use Docker Compose in CI, a remote preview or both, depending on the project.

## 1. Define scope and isolation

- Detect the stack, services, build commands, CI provider, deploy mechanism and persistent dependencies. Identify the repository, PR and SHA. Use a stable identifier per PR and record the SHA actually deployed.
- Separate networks, databases, queues, volumes, credentials and resource names per run or PR, depending on the mode. Use data from [safe-test-data](../safe-test-data/SKILL.md) and sandboxes for payments, notifications and webhooks. Keep production access out of the temporary environment.
- Run PRs from forks or untrusted code without privileged secrets. For remote previews that need credentials, reuse the project's authorization flow for the reviewed SHA. Separate untrusted builds from privileged steps and validate the origin of the artifacts consumed.

## 2. Run in CI with Docker Compose

- Reuse the project's Compose files with test overrides when necessary. Use a unique project name per run and avoid fixed ports when runs are concurrent.
- Validate the configuration, bring the services up, wait for readiness with a timeout, apply migrations and load fixtures into the temporary database. Run smoke tests and integration tests through the normal entry point. Collect sanitized logs and results before cleanup.
- Configure cleanup even after failure or cancellation when the runner allows it. Remove only resources identified as belonging to the run. Preserve external volumes and shared resources. On persistent runners, configure reconciliation of the orphaned environments identified.

## 3. Publish remote previews

- Reuse the existing deploy provider and integration. For Vercel, consult [vercel-auto-deploy](../vercel-auto-deploy/SKILL.md). Define one publisher per trigger and include a temporary database, queues or workers when the flow needs them.
- Create or update the preview per PR, serialize concurrent operations and prevent an old job from overwriting a newer SHA. Verify the URL, access control, the SHA being served, the test configuration and service health. On partial failure, check the state before repeating.
- When the PR closes, deactivate the preview and clean up the environment's own resources according to the policy. Use expiry and reconciliation for lost events. Confirm the ownership link before removing each resource and record cleanup failures. Preserve shared environments.

## 4. Validate and deliver

- Verify creation, commit update, tests, startup failure and cleanup. Test two concurrent PRs, or use simulation when the provider is not available.
- Deliver the configurations, commands, evidence and state per environment. Include the validated SHA, test results, the URL when available, the expected access and the expiry deadline. Record the remote steps that remained pending. In partial installations, if a referenced sibling skill is not installed locally, apply the equivalent minimal check and record what was left out of scope or pending instead of failing.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a PR that changes an API and a RabbitMQ worker, bring up the API, database, broker and worker in the CI Compose. Apply migrations with synthetic data and confirm that the published event is consumed. If there is a remote preview, tie the URL to the SHA that was tested and clean up its resources when the PR closes.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
