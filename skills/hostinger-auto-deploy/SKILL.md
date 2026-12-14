---
name: hostinger-auto-deploy
description: Use when configuring or maintaining independent automatic deployments to Hostinger shared hosting or a Hostinger VPS. Use também para configurar ou manter deploy automático na Hostinger hPanel ou VPS.
---

# Automated deployments to Hostinger

Configure a dedicated Hostinger pipeline with its own triggers, credentials, checks, and rollback. Verify the account, site, domain, environment, revision, and target path before enabling deployment.

## 1. Identify the target

- Identify the stack, build command, artifact directory, runtime, persistent services, and migrations. Confirm from the plan or configuration whether the target is hPanel or VPS. Resolve ambiguity before editing deployment configuration.
- Verify runtime, Git, SSH, or SFTP support on the actual plan. Use managed deployment for hosted Node.js apps when available. For static or PHP sites, confirm the exact document root or subdirectory. Preserve uploads, configuration, secrets, data, and files belonging to other sites.

## 2. Configure the pipeline

- Use the plan's deployment integration where appropriate. With external CI, validate builds and tests, identify artifacts by commit, and deploy from an authorized branch or tag. Serialize deployments to the same target. Use protected secret storage, least-privilege credentials, and host key verification for SSH or SFTP. Restrict production credentials to reviewed code.
- For hPanel, publish only the expected artifact and preserve shared files. Stage the release before activation where supported. For direct synchronization, verify a backup, inspect the change list, and delete only files known to be pipeline-managed.
- For a VPS, reuse the project's process manager or Compose setup. Stage a separate release with a versioned artifact and protected configuration. Validate before cutover, switch atomically where supported, and retain the previous artifact. For Compose, pin images by tag or digest, preserve volumes, and document how to restore the prior revision.
- Plan migrations for compatibility with both releases. Preserve data and document any database recovery required for code rollback.

## 3. Verify

Validate configuration, build, and tests. On an authorized target, verify TLS, a health endpoint or principal workflow, assets, logs, and the served revision. Test recovery in a suitable environment. Record trigger, artifact, target, results, rollback, and pending checks. Enable triggers or deploy to production only within the authorized scope.

## Deliverables

Deliver the configured pipeline, evidence of the expected deployed version, rollback instructions, and outstanding checks.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a domain whose subdirectory contains uploads, confirm the path and exclude uploads from managed files. If post-deployment validation fails, restore the previous release while preserving data received since the backup.
