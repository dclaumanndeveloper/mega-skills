---
name: secure-support-impersonation
description: "Use when reviewing or implementing support impersonation, temporary access for support agents to view a customer account as the user. Use ao revisar ou implementar acesso temporário de suporte à conta do cliente para reproduzir problemas como o usuário."
---

# Secure support impersonation

## Part 1 — Reading and diagnosis

1. Gather the support policy, a redacted ticket, administrative routes and available logs. Check whether synthetic data or a masked diagnostic view can resolve the issue without opening the account.
2. Map who requests, approves, consents to and revokes access. Identify the operator, customer, tenant, required resources, purpose and deadline per ticket. Record gaps in consent and separation of duties.
3. Trace an action from the UI through the API, queues and audit trail. Check whether the operator remains identifiable and the server restricts the session even when the customer is an administrator.

In **read-only mode**, deliver the flow and a matrix of allowed and denied actions. Record findings as `Severity | Origin | Evidence | Applicability/Status | Recommended action`. Stop without opening live sessions or changing the project.

For a full review or audit, deliver and verify both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Report generation failures.

## Part 2 — Implementation and testing

1. Require recent operator MFA, an active ticket, independent approval and recorded customer consent for the scope and duration. Deny incomplete requests. Never request customer passwords or reuse customer sessions.
2. Bind a temporary server-side grant to the operator, account, tenant and ticket. Isolate the support session from normal sessions. At each action validate the grant and intersect customer permissions, support role permissions and approved scope.
3. Default to explicitly allowed reads and mask sensitive fields. Block payments, refunds, exports, credential or permission changes and further delegation. Enforce these rules in APIs and asynchronous workers.
4. Display a persistent banner showing the assisted account, tenant, time remaining and exit control. Notify the customer at start and end and let them revoke access immediately.
5. Record requests, approvals, session start, allowed and denied actions and termination with actual operator, target account, tenant, ticket, timestamp and outcome. Exclude secrets and private content. Deny access if mandatory audit records cannot be saved.
6. Invalidate grants on expiry, ticket closure, permission loss or consent withdrawal. Close active connections, clear local session data and recheck pending tasks before execution.
7. Automate tests with two fictional tenants. Cover missing approval, allowed reads, tenant switching, writes denied by the API, expiry and revocation across two open tabs. Verify attribution in logs and continuity of the customer's normal session.

Deliver changes, test results, known limits and a procedure to disable the feature and invalidate active grants.

### Example

To reproduce an issue on the orders page, let support view the approved order with masked fields. Verify that a refund is denied and refreshing the page after revocation returns no data.

## Related skills

- [authorization-and-tenant-isolation](../authorization-and-tenant-isolation/SKILL.md) for cross-tenant policies.
- [security-audit-logging](../security-audit-logging/SKILL.md) for event integrity and retention.

In a partial installation, apply the equivalent minimum checks and record what is pending.
