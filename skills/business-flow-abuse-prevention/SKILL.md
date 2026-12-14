---
name: business-flow-abuse-prevention
description: "Use when defending business flows such as coupons, referrals, reservations, or credits with server-side invariants. Use para proteger regras de negócio em cupons, indicações, reservas e créditos."
---

# Business flow abuse prevention

## Part 1 — Review and diagnosis

1. Inventory flows involving value and their entry points, including APIs, workers, and administrative operations. Identify who can initiate, approve, and cancel each transition and which record is authoritative.
2. Express rules as verifiable invariants. Record permitted states, entity, organization, units, validity, and handling of cancellation or expiration. Examples include one redemption per eligible account and total active reservations within available capacity.
3. Identify where each rule is checked and where effects commit. Map concurrency, legacy workflows, coexisting versions, and external effects. Define indicators of existing violations and criteria for measuring impact on legitimate activity.

In **read-only mode**, deliver the matrix `Flow | Rule | Source of truth | Control point | Evidence`. Record findings as `Severity | Source | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Enforce rules on the server across all paths that produce effects. Verify identity and eligibility server-side. Calculate amounts and limits from authorized records using current rules.
2. Keep validation and commitment within the same atomic boundary. Use uniqueness constraints, conditional writes, or suitable transactions. In distributed workflows, reserve capacity and make confirmation, expiration, and compensation observable.
3. Reuse idempotency and reconciliation for retries and uncertain outcomes. Record operations and pending effects according to project guarantees. Document administrative exceptions with identity, reason, scope, and deadline.
4. Validate with synthetic data and isolated integrations. Cover permitted transitions, missing eligibility, exact limits, legacy data, cancellation, expiration, and concurrency. Verify persisted invariants after relevant commits and partial failure recovery. Confirm that declined operations produce neither benefits nor external effects.
5. Monitor confirmed violations, declines, and abandonment of legitimate flows. Reconcile against the authoritative record. Define how to handle preexisting cases and limit data changes to authorized scope.

## Deliverables

Deliver versioned rules, control points, test evidence, metrics, and rollout and rollback plans. Mark unverified integrations and states.

See `../idempotency-and-reconciliation/SKILL.md` for safe retries and `../rate-limiting-and-backpressure/SKILL.md` for traffic limits.

## Related skills

- [ddos-waf-and-bot-protection](../ddos-waf-and-bot-protection/SKILL.md) for traffic and bot abuse before business rules apply.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a first-purchase coupon, enforce one redemption per account on the server even under concurrent requests. Ensure order cancellation cannot release the coupon for improper reuse and enforce the same rule in the admin console and refund worker.

In a partial installation, use equivalent guarantees from storage and integrations.
