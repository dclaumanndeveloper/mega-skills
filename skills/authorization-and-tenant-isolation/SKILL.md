---
name: authorization-and-tenant-isolation
description: "Use when auditing or implementing role-based and attribute-based authorization, organization invitations and tenant isolation. Use ao revisar ou implementar RBAC, ABAC, convites para organizações e isolamento entre organizações."
---

# Authorization and tenant isolation

## Part 1 — Reading and diagnosis

For invitations, identify who may invite, which roles they may delegate and how recipients prove identity. Trace issuance, resend, acceptance, expiry and revocation through membership creation.

1. Read the entry points, the identity, membership and role models, and the existing policies. Include APIs, asynchronous jobs, exports, files, search indexes and caches. Identify the trusted source of identity and of the active organization.
2. Build a matrix of subject, action, resource and organization. Use RBAC for role permissions and ABAC for context conditions such as active membership, ownership and resource state. Record precedence rules, explicit sharing, service accounts and administrative operations.
3. Find where each decision is enforced and how membership and role changes propagate. Deliver the matrix, the gaps with evidence and acceptance criteria. For audit requests, finish after the report.

## Part 2 — Implementation and testing

1. Reuse the stack's authorization layer. Validate membership in the organization and enforce the policy on the server. Derive identity and attributes from trusted sources and treat received identifiers as resource selectors subject to authorization. Deny by default for actions with no applicable rule.
2. Apply organization scope to reads and writes, including aggregations and batch operations. Preserve the scope in caches, queues, search and storage. If the database has row-level policies, check the identity the application uses, the pool configuration and the roles that can bypass that protection.
3. Check authorization when scheduling and running jobs that act on behalf of users, according to the defined policy. For private files, authorize link issuance and limit link lifetime. Define a revocation propagation deadline and invalidate cached permissions within it.
4. Test the matrix in an isolated environment with fictitious organizations and accounts. Cover allowed and denied access, role changes, revocation, batch operations and the separation of cache, search and export results. Include tests of the authorized administrative flows.
5. Deliver the changes, the test results and the adopted policies. Document exceptions, the revocation deadline and the migration plan for existing memberships.

### Organization invitations

- Authorize the inviter on the server. Bind each invitation to the tenant, recipient, permitted role and deadline. Generate a high-entropy random token, store only its hash and invalidate the previous version on resend. Keep tokens out of logs.
- Opening the link only displays a confirmation. Require explicit acceptance in an authenticated session with CSRF protection and a verified identity matching the recipient. Recheck inviter permission, role and current tenant policy.
- In one transaction consume only a pending, unexpired and unrevoked invitation and create membership once. Preserve existing members' roles. Record issuance, acceptance, refusal and revocation with actor, tenant and outcome.
- Test valid acceptance, mismatched recipient, another tenant, resend, expiry, permission loss and revocation. Two concurrent acceptances must produce at most one membership without privilege escalation.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For an API where the order identifier comes in the URL, check the user's organization on the server for every access and test that a user from another organization is denied when requesting the same identifier.

## Related skills

- [dual-control-and-approval-workflows](../dual-control-and-approval-workflows/SKILL.md) for business approval thresholds and separation of duties.
- [secure-support-impersonation](../secure-support-impersonation/SKILL.md) for support sessions in customer accounts.
- [authentication-and-session-management](../authentication-and-session-management/SKILL.md) for identity, login and sessions.
- [subscription-entitlements-and-quotas](../subscription-entitlements-and-quotas/SKILL.md) for plan-based features and limits.

In a partial installation, apply the equivalent minimum checks and record what is pending.
