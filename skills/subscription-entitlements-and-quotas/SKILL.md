---
name: subscription-entitlements-and-quotas
description: "Use when designing or implementing plan-based feature access, seat limits, or usage quotas for subscription products. Use também para projetar ou implementar acesso a funcionalidades por plano, limites de assentos e cotas de uso em produtos por assinatura."
---

# Plan-based access and quotas

## Part 1 — Review and planning

1. Review account, subscription, and user models, existing authorization rules, and flows that create seats or consume resources. Locate all relevant entry points, including APIs, background jobs, and batch operations.
2. Build a matrix of features, seat and usage limits, units, renewal windows, and behavior at the limit for each plan. Identify the account or organization that owns the quota. Document pending invitations, cancellations, and previously recorded usage.
3. Identify the subscription source of truth. Define when upgrades, downgrades, cancellations, and grace periods affect access. Specify how to handle existing accounts above a new limit and document exceptions with effective dates and an audit trail.
4. Deliver the matrix, enforcement points, evidence of gaps, and a rollout plan with migration, rollback, and acceptance criteria. Stop here for diagnostic-only requests.

## Part 2 — Implementation and testing

1. Reuse existing authorization. Validate identity, account membership, resource permissions, and plan entitlements on the server. The interface can display the plan and remaining quota using the same criteria.
2. Version plan rules as needed to preserve existing agreements. Apply subscription updates idempotently and protect state against stale or out-of-order events. If caching is used, define invalidation and the maximum revocation propagation delay.
3. Check the remaining quota and record consumption atomically. Identify records by account, resource, and window. Reuse an idempotency key for retries. For cross-service effects, define reservation, confirmation, release, and reconciliation.
4. Enforce seat limits on operations that change occupancy. Define usage window boundaries and late-event handling. Return the denial reason and, where applicable, remaining quota and renewal date.
5. Test allowed and blocked features, account isolation, the last available unit, concurrent usage, event replay, renewals, upgrades, downgrades, and grace period expiry. Include mid-operation failures and an unavailable rules source.
6. Deliver the changes and test evidence. Document decisions for legacy accounts and metrics for denials, delayed plan changes, and usage discrepancies.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a plan with a five-user limit, enforce the limit on the server, handle downgrades for accounts already over the limit, and verify counts during concurrent requests.

## Related skills

- [subscription-billing](../subscription-billing/SKILL.md) for billing, renewal, and delinquency rules that inform access decisions.
- [api-product-and-developer-portal](../api-product-and-developer-portal/SKILL.md) for public API plans and quotas.
- [product-pricing-and-packaging](../product-pricing-and-packaging/SKILL.md) for plan and limit design.

In a partial installation, apply equivalent minimum checks and record open items.
