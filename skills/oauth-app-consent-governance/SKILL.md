---
name: oauth-app-consent-governance
description: "Use when reviewing, approving, narrowing, or revoking third-party OAuth app grants in SaaS tenants. Use para revisar, aprovar, reduzir ou revogar concessões OAuth a aplicativos de terceiros em ambientes SaaS."
---

# Third-party OAuth app governance

## Part 1 — Review and diagnosis

1. Inventory applications and integrations in Microsoft 365, Google Workspace, GitHub, or equivalent services. Record stable IDs, publisher, organization or tenant, internal owner, affected users or installations, and last review date.
2. Map user and administrator consent, delegated scopes, app permissions, and platform-specific grants. Include domain-wide delegation and GitHub App installations where applicable, and identify the access type explicitly. Distinguish requested, granted, and effective permissions.
3. Connect each permission to approved data, operations, and purpose. Verify evidence sources and dependencies such as scheduled jobs. Treat inactivity as a review signal and confirm occasional access needs with owners before revoking grants.
4. Check platform documentation for the effects of removing consent, revoking tokens, or disabling an integration. Identify residual access windows, propagation behavior, and supported procedures for reducing privileges and restoring operations.

In **read-only mode**, deliver the matrix `App | Grant | Effective access | Purpose | Owner | Proposed decision`. Record findings as `Severity | Source | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Use platform controls to require approval for new integrations and scope expansion. Verify publisher, identifier, purpose, and requested permissions. Record approvals, exceptions, expiration dates, and owners without storing tokens.
2. Narrow grants in stages. Where reauthorization is required, replace the grant with the approved scopes and verify old access is removed. Reassess delegated and app permissions, including separate access paths within the same integration.
3. In an authorized isolated environment, use a test app and test data to verify allowed and denied operations. After revocation, test new authorization, refresh, and previously issued tokens as supported. Confirm outcomes at the protected resource, record propagation time, and check queued or scheduled tasks.
4. After each stage, verify authorized integration health and permissions in each affected tenant. Prepare recovery by an authorized owner within approved scope. Monitor new scope requests, applications without owners, and expiring exceptions.

## Deliverables

Deliver the inventory, decisions, changes, sanitized evidence, and rollback or reauthorization plan. Record visibility gaps and residual access windows observed or pending verification.

See `../authentication-and-session-management/SKILL.md` for application sessions and `../cloud-iam-least-privilege/SKILL.md` for cloud resource access. In a partial installation, use native service controls and the project's approval process.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

When reviewing a tenant's third-party apps, list grants and scopes, confirm dependencies with owners, and revoke unused or excessive permissions.
