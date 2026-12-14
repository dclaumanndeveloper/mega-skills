---
name: subscription-billing
description: "Use when reviewing, designing, implementing, or testing fixed-price subscriptions and usage-based billing (e.g. recurring subscription plans, proration on upgrade or downgrade, free trial, renewal, per-usage charges). Use também para revisar, projetar, implementar e testar assinaturas de preço fixo e cobrança por uso (p. ex.: assinatura recorrente, cobrança proporcional em upgrade ou downgrade, teste grátis, renovação e cancelamento)."
---

# Recurring billing and subscriptions

Use Part 1 for review and planning. Use Part 2 when the request includes implementation and testing. Confirm business rules and billing states with the product owner.

## Part 1 — Review and planning

- Inventory plans, price versions, currencies, billing cycles, time zones, trials, cancellations, discounts, credits, and access rules. Identify the sources of truth for subscriptions, usage, invoices, and payments. Define when access changes at each transition.
- For fixed prices, define renewal, upgrades, downgrades, and proration. For usage billing, define units, sources, aggregation, tiers, allowances, and measurement windows. Specify how to handle late and duplicate events and adjustments after invoice close.
- Document precision, rounding, limits, declined payments, charge attempts, and pending states. Compare provider capabilities with product requirements and deliver the plan, sample invoices, and acceptance criteria.

In **read-only mode**, deliver billing states, business rules, and incorrect billing risks using `Severity | Origin | Evidence | Applicability/Status | Recommended action`. Leave the project unchanged.

## Part 2 — Implementation and testing

- Reuse the project's provider and SDK. Version plans and prices while preserving terms for existing subscriptions. Model explicit transitions and distinguish product access, subscription state, invoices, and payments.
- For usage billing, record the event, account, timestamp, unit, and quantity. Set a stable identity at the source, deduplicate events, and aggregate by measurement window. Pin the rate version and preserve close evidence. Track late adjustments under the approved policy.
- Validate and process webhooks with [transactional-inbox](../transactional-inbox/SKILL.md). Handle out-of-order events and query provider state when results conflict or are unclear. Use stable identities when creating subscriptions, invoices, and adjustments as described in [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md).
- Reconcile line items, totals, credits, and payments against the source of truth. If a ledger exists, link confirmed movements as described in [financial-ledger-and-audit-trail](../financial-ledger-and-audit-trail/SKILL.md). Protect credentials and payment data.
- In a sandbox, test renewal, prorated upgrades, cancellation, declined payments, duplicates, event ordering, tier boundaries, and usage arriving before and after close. Check amounts, balances, and access at every transition. Deliver code, configuration, verified examples, and open items. Real charges and production changes require authorization for the operation.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a monthly plan with additional usage charges, simulate a mid-cycle upgrade and a usage event delivered twice. Verify the prorated charge, usage tier, resulting invoice, and when access changes. Redeliver a webhook and confirm the result remains consistent.

## Related skills

- [payment-checkout-integration](../payment-checkout-integration/SKILL.md) for checkout integration.
- [product-pricing-and-packaging](../product-pricing-and-packaging/SKILL.md) for defining what to charge before implementation.

In a partial installation, apply equivalent minimum checks and record open items.
