---
name: vercel-auto-deploy
description: Use when configuring or maintaining independent Vercel preview and production deployments through Git integration or custom CI. Use também para configurar ou manter deploy automático e previews na Vercel.
---

# Automated deployments to Vercel

Configure a dedicated Vercel deployment workflow. Verify the team, project, repository, root directory, revision, and environment on each deployment.

## 1. Identify the configuration

- Detect the framework, package manager, build command, expected output, Git integration, and actual production branch. For monorepos, verify the root directory and shared build dependencies.
- Configure previews according to branch and PR policy. Use the project's configured production branch. Verify separate Preview and Production variables and keep secrets out of code, artifacts, and logs.

## 2. Choose the deployment owner

- Prefer Git integration for compatible projects. Use CI for tests and follow project policy for deployment checks and branch protection. Respect fork-preview policy and isolate privileged credentials from untrusted code.
- Use the CLI in CI when build or promotion needs extra control. Assign one publisher per environment and trigger. Resolve duplicate triggers with the existing integration before enabling the workflow.
- For custom CI, pin the CLI version, verify organization and project IDs, and scope the token to authenticated steps in a protected environment. For prebuilt deployments, pull configuration and variables for the matching environment and check documented limits. Serialize promotions to the same target.

## 3. Verify and promote

- Verify build, deployment status, revision, URL, and relevant smoke tests. For promotion after testing, create a production deployment without assigning domains, verify it, and promote that same authorized deployment.
- Retain a valid production deployment for rollback. Check domains, automatic assignment after rollback, and compatibility with data changes. Enable triggers, promote, or roll back production within authorization.
- Deliver configuration, triggers, verified project and environment, available URLs, and rollback instructions. Record whether the pipeline was prepared or verified on the target.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a Git-integrated monorepo with `apps/web`, retain one publisher for the production branch. Run CI tests and keep deployment credentials out of fork runs.

- [Vercel Git integration](https://vercel.com/docs/git)
- [Vercel deployments](https://vercel.com/docs/deployments)

## Related skills

- [preview-environments](../preview-environments/SKILL.md) for per-PR preview environments.

In a partial installation, apply the equivalent minimum checks and record any pending work.
