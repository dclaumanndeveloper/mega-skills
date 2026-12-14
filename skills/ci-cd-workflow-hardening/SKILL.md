---
name: ci-cd-workflow-hardening
description: "Use when auditing or hardening CI/CD workflows, pull request trust boundaries, runner isolation, pipeline permissions, or deployment identity. Use para auditar e reforçar pipelines de CI/CD, permissões, isolamento de runners e identidades de deploy."
---

# CI/CD pipeline hardening

Use on GitHub Actions, GitLab CI, Azure Pipelines and equivalent platforms. Confirm the effective permissions on the platform, including organization, project and environment settings.

## Part 1 — Reading and diagnosis

1. Inventory triggers, references, reused workflows, jobs, runners and environments. Record who can change the code each job runs and which tokens, secrets, network permissions and deploy credentials that job receives.
2. Trace the data that crosses trust boundaries. Include pull request inputs, parameters, outputs, caches and artifacts. Identify where release or deploy jobs consume data produced under lower permissions and how they validate its origin.
3. Compare declared permissions with effective ones. Review branch and environment protections, release approval, credential lifetime and runner isolation. Catalog third-party actions, images and templates and how their versions are verified and updated.

In **read-only mode**, deliver the matrix `trigger | code executed | identity | accessible resources`, the findings and a prioritized remediation plan. Record findings as `Severity | Origin | Evidence | Applicability/State | Recommended action`.

## Part 2 — Implementation and validation

1. Separate jobs that run code from external contributions from privileged jobs. Limit the former to minimal tokens, isolated runners and disposable resources. Cut releases from authorized revisions of protected references. Treat external inputs as data and keep them out of interpolated commands.
2. Define minimal permissions per job and remove unnecessary credentials. For deploys, use OIDC where supported and restrict trust at the provider by repository or project identity, audience, and an authorized reference or environment according to the verifiable claims. Use short-lived credentials and environments protected by approvals.
3. Pin external actions and templates to immutable revisions and images to digests. Keep update review in place. Separate caches by trust level and make privileged jobs accept only artifacts of verified origin and digest. Prefer ephemeral runners for external code and keep privileged runners dedicated to trusted jobs.
4. Validate in a disposable project or environment. Use harmless jobs from a protected branch, an internal PR and a fork PR where applicable. Check the effective permissions, the absence of real credentials and the refusal of access to a test resource by an identity without permission.
5. Rehearse the publishing flow in staging. Verify environment approval, the expected identity and the artifact digest. Test the rejection of an artifact from a different origin with benign fixtures and confirm that cancellations and retries leave no credentials, processes or files on the runner.

## Delivery

Deliver the reviewed matrix, the pipeline changes, the validation evidence and a rollback plan. Flag settings that live outside the versioned code and controls not yet verified.

See `../secrets-and-credential-management/SKILL.md` for rotation and `../sbom-and-artifact-provenance/SKILL.md` for signing and attestations. In a partial installation, use the project's equivalent controls and the platform documentation.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If a workflow runs code from a fork PR with access to secrets, separate secret-free validation from publishing, limit the token's permissions to the minimum and pin third-party actions to an immutable version.
