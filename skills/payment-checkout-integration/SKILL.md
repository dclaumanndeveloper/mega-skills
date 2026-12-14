---
name: payment-checkout-integration
description: "Use when designing, implementing, or testing provider-backed checkout for one-time payments and subscriptions. Use também para projetar, implementar e testar checkout com provedor de pagamento para cobranças únicas e assinaturas."
---

# Checkout and payment integration

## Part 1 — Review and planning

1. Review the purchase flow, order and subscription models, existing integrations, and official provider documentation. Identify currencies, payment methods, confirmation windows, and recurring payment support per method.
2. Map one-time payments and subscription checkout. Identify the sources of truth for pricing, charges, orders, and access. Document pending, approved, declined, and expired states, plus partial and full refunds.
3. Choose hosted checkout or the provider's tokenized components. Map the data that passes through the project, credentials per environment, and responsibilities for payment authentication and data handling.
4. Deliver a plan with API contracts, provider events, acceptance criteria, and a reconciliation strategy. Stop here for diagnostic-only requests.

## Part 2 — Implementation and testing

1. Create checkout sessions on the server from an authorized order or plan. Resolve price and currency on the server and link each session to the account and internal record. Reuse the idempotency key for attempts of the same operation.
2. Use one-time mode for one-time purchases and recurring mode for subscriptions. Reuse the existing renewal and delinquency workflows. Keep secrets server-side and use the provider's official integration to keep card data out of the backend and logs.
3. Verify webhook signatures as documented by the provider. Persist events with deduplication and handle out-of-order delivery using valid transitions or provider API queries. Update orders, subscriptions, or access after authenticated confirmation. Use the browser return page to show progress.
4. Implement authorized refunds, cap the amount at the refundable balance, and prevent duplicate effects. Reconcile charges and refunds with orders and financial records using provider identifiers. Record discrepancies with diagnostic context and omit sensitive data.
5. In a sandbox, test approved, declined, pending, and expired payments, abandoned checkout, duplicate and out-of-order notifications, initial subscriptions, renewal failures, and partial and full refunds. Verify account isolation and timeout recovery without duplicate charges.
6. Deliver the changes and validation evidence. Document how to track pending payments, webhook failures, and reconciliation discrepancies.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Create the checkout session on the server. Use the signed webhook as payment confirmation and the browser return page to display progress. Handle duplicate events and test in the provider's sandbox.

## Related skills

- [subscription-billing](../subscription-billing/SKILL.md) for renewal, usage billing, and delinquency.
- [financial-ledger-and-audit-trail](../financial-ledger-and-audit-trail/SKILL.md) for accounting records and audit trails.
- [electronic-invoicing-and-tax-compliance](../electronic-invoicing-and-tax-compliance/SKILL.md) for issuing tax documents after payment confirmation.
- [pix-and-boleto-payments](../pix-and-boleto-payments/SKILL.md) for Pix and boleto charges, webhooks, and bank reconciliation in Brazil.

In a partial installation, apply equivalent minimum checks and record open items.

See [payment-disputes-and-chargebacks](../payment-disputes-and-chargebacks/SKILL.md).

See [inventory-and-stock-reservations](../inventory-and-stock-reservations/SKILL.md).

See [shopping-cart-and-price-quotes](../shopping-cart-and-price-quotes/SKILL.md).
