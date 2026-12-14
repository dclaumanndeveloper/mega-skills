---
name: dual-control-and-approval-workflows
description: "Use when implementing or auditing maker-checker workflows, dual control, separation of duties and approval thresholds for business transactions. Use ao revisar ou implementar dupla aprovação, segregação de funções e alçadas por valor e risco em operações de negócio."
---

# Dual control and approval workflows

## Part 1 — Reading and diagnosis

1. Gather the current policy, approval hierarchy, delegations, routes, queues and redacted logs. Trace a critical business request through to its effect, including batches and integrations.
2. Build a matrix by tenant, operation, amount band, currency and risk. Record the requester, eligible approvers per stage, order, distinct person count, deadline and rejection rule. Distinguish one maker and one checker from two independent approvals in addition to the requester.
3. Compare the matrix with actual server decisions. Identify conflicts from combined roles, multiple accounts per person, substitutes and delegations. Find gaps between bands and aggregation rules for split transactions. Flag unknown thresholds for the policy owner.

In **read-only mode**, deliver the matrix and findings as `Severity | Origin | Evidence | Applicability/Status | Recommended action`. Do not change rules or authorize transactions. For a full review or audit, deliver and verify both `.md` and `.pdf` reports following project-review-router. In standalone installations render the Markdown locally with summary, evidence, severity, actions and limits. Report generation failures.

## Part 2 — Implementation and testing

1. Compute approval levels on the server with exact monetary values and a versioned policy. Block execution if no rule applies. Show approvers an immutable request version with destination, amount, currency, reason and other material terms.
2. Record authenticated decisions by person, tenant, stage and version. Prevent self-approval and counting the same person twice, including through delegation. Enforce order and quorum at each level. Final rejection, expiry or revocation before execution blocks that version.
3. Invalidate votes and submit a new version when transaction details change. Recheck policy, eligibility, deadline and quorum before execution. Recalculate levels and require fresh approval if the applicable policy changed.
4. Serialize the final decision, revocation and execution claim on the same request. Atomically transition from approved to executing and persist a unique execution intent per operation. In workers check the version before the effect. Reuse the idempotency key and reconcile uncertain outcomes before retrying. After the effect, handle any reversal as a separate operation.
5. Record requester, approvers, delegations, policy, version, timestamps, reasons and outcome in a protected trail. Notify responsible parties of pending requests, decisions and deadlines without disclosing sensitive data. Require authentication to decide.
6. Automate isolated tests below, at and above each threshold. Cover risk changes, self-approval, duplicate votes, skipped stages, beneficiary changes, role loss and expiry. Race the final vote against revocation and run two workers concurrently. Verify at most one effect and none when revocation wins.

Deliver the versioned matrix, changes, tests and a rollback plan that keeps pending requests blocked.

### Example

If a refund requires management approval followed by finance approval, verify that one person holding both roles can vote only once. Changing the destination after the first vote must restart both stages.

## Related skills

- [authorization-and-tenant-isolation](../authorization-and-tenant-isolation/SKILL.md) for tenant permissions.
- [ai-agent-action-approval](../ai-agent-action-approval/SKILL.md) for approving AI agent tools.
- [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md) for reconciling external effects.

In a partial installation, apply the equivalent minimum checks and record what is pending.
