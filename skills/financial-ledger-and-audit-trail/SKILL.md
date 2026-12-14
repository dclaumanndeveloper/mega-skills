---
name: financial-ledger-and-audit-trail
description: "Use when reviewing or implementing a double-entry financial ledger for payments, partial refunds, fees, settlements, or internal wallets and balances. Use também para revisar ou implementar um livro-razão de partidas dobradas para pagamentos, estornos parciais, taxas, liquidações ou carteiras e saldos internos."
---

# Financial ledger and audit trail

Use Part 1 to diagnose and plan in read-only mode. Use Part 2 when the request includes implementation and testing. Confirm accounting rules with the finance owner.

## Part 1 — Review and planning

- Map sources, accounts, currencies, owners, and authorization, capture, refund, settlement, and transfer states. Distinguish pending, available, and posted amounts. Identify when each operation produces an entry and which source verifies the movement.
- Model double-entry accounting for charges, full and partial refunds, fees, payouts, credits, debits, and wallet transfers. Define direction, precision, rounding, and invariants per currency. For currency exchange, model the offsetting entries for each currency and record the exchange rate and rounding.
- Review balance close, provider references, and duplication or concurrency risks. Deliver a matrix of operations and expected entries, balance rules, reconciliation criteria, and open items.

## Part 2 — Implementation and testing

- Record all debits and credits in one transaction and verify that entries balance per currency before committing. Use integer minor units according to the currency exponent or exact decimals as required by the contract. Preserve posted entries and correct them with new entries linked to the original.
- Use a stable identity and enforce uniqueness per logical operation. Handle repeated and out-of-order notifications. For partial refunds, validate the cumulative amount against the eligible total atomically, including concurrent requests. Distinguish a refund request from provider confirmation.
- For wallets, calculate the balance from the ledger or a reconcilable projection. Enforce balance limits and holds within the transaction that authorizes the movement. Test concurrent debits and ensure that each hold can be released or consumed only once.
- Record the initiating person or service, occurrence and posting times, source references, relationships between entries, and approvals for manual adjustments. Restrict access and keep secrets and unnecessary payment data out of the ledger and logs.
- Reconcile movements and balances against statements and internal records by account, currency, and period. Account for settlement delays, fees, and differences between gross and net amounts. Use [cross-system-data-reconciliation](../cross-system-data-reconciliation/SKILL.md) to investigate discrepancies and [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md) for safe retries.
- In a test environment or sandbox, verify balancing, duplicates, concurrency, partial refunds, fees, transfers, balance reconstruction, and reconciliation. Deliver the design, code, migrations, evidence, and open items. Real movements and production adjustments require authorization for the environment and operation.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

After confirming a partial refund, post a new entry linked to the original capture. Redelivery should produce the same result without duplicating the movement. Verify the reconstructed balance and reconcile the refund against the provider statement.

## Related skills

- [monetary-data-and-currency-conversion](../monetary-data-and-currency-conversion/SKILL.md) for representing amounts and converting currencies.
- [electronic-invoicing-and-tax-compliance](../electronic-invoicing-and-tax-compliance/SKILL.md) for tax documents and calculations.

In a partial installation, apply equivalent minimum checks and note what remains open.

See [marketplace-seller-payouts](../marketplace-seller-payouts/SKILL.md).
