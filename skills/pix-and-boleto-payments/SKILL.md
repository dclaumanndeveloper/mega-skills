---
name: pix-and-boleto-payments
description: "Use when charging in Brazil with Pix or boleto: dynamic and due-date Pix charges, QR codes, boleto issuance and registration, payment webhooks, expiration, refunds, and reconciliation with bank statements and return files (e.g. receive by Pix, issue boleto, Pix webhook not arriving, payment confirmed but order unpaid, conciliação). Use para cobrar no Brasil com Pix ou boleto: cobranças Pix imediatas e com vencimento, QR Code, emissão e registro de boleto, webhooks de pagamento, expiração, devoluções e conciliação com extrato e arquivos de retorno (p. ex.: receber por Pix, emitir boleto, webhook do Pix não chega, pagamento confirmado mas pedido em aberto, conciliação)."
---

# Pix and boleto payments

This skill covers **Brazilian bank-rail payments that confirm asynchronously**. Use [payment-checkout-integration](../payment-checkout-integration/SKILL.md) for card and provider-hosted checkout, [subscription-billing](../subscription-billing/SKILL.md) for recurring charges, [payment-disputes-and-chargebacks](../payment-disputes-and-chargebacks/SKILL.md) for disputes, and [electronic-invoicing-and-tax-compliance](../electronic-invoicing-and-tax-compliance/SKILL.md) for tax documents.

## Part 1 — Reading and planning

1. Identify the receiving institution or payment provider, the account holder, the environments (sandbox and production), and the official documentation for the Pix API, boleto registration, and webhooks. Treat the provider's current documentation and the Central Bank rules as the source of truth, and note the sandbox's limits.
2. Choose the instrument per use case. Use an immediate (dynamic) Pix charge for checkout, a due-date Pix charge for invoices with a deadline, and a boleto when the payer needs a bank slip or a long deadline. Record amounts, deadlines, fines, interest, discounts, and who may pay (payer's tax ID restriction, if any).
3. Map the lifecycle: created, awaiting payment, paid, expired, cancelled, refunded or partially refunded, and rejected. Boleto compensation can take business days, and Pix confirmation is near-instant but a webhook can still be late or lost. Document which state grants access or releases goods.
4. List identifiers to store: your internal charge ID, the provider's transaction ID (`txid` or equivalent), the end-to-end ID of each Pix payment, the boleto's our-number and barcode line, and refund IDs.
5. Plan reconciliation: provider webhook, charge query API, bank statement, and boleto return files. Name the source of truth for each and who handles mismatches.

In **read-only mode**, deliver findings as `Severity | Source | Evidence | Applicability/Status | Recommended action` and do not call production endpoints.

## Part 2 — Implementation and validation

1. Create each charge on the server from an authorized order, with the amount, expiration, and payer data resolved server-side, and an idempotency key so retries do not create a second charge. Show the QR code and the copy-and-paste code (Pix) or the barcode line and PDF link (boleto) with the amount and deadline.
2. Receive webhooks over an authenticated channel as the provider documents. Pix webhooks are typically protected with mutual TLS, but some providers let you skip it and offer alternatives such as a secret in the URL or an IP allowlist, so confirm what your provider requires and prefer mutual TLS when available. Respond quickly, persist the raw event, deduplicate by event and end-to-end ID, and process asynchronously. Never trust the browser's return page as proof of payment.
3. Before releasing access or goods, confirm the paid amount and status by matching the charge ID and amount, and query the provider when an event is missing or out of order. Handle payments that arrive after expiration, overpayment or underpayment, a payment for a cancelled order, and duplicate payments by an explicit rule.
4. Implement refunds (Pix returns refer to the original end-to-end ID) with authorization, a cap at the refundable balance, partial refund support, and a record of the reason. Plan for boleto refunds through a separate transfer.
5. Reconcile daily: compare provider charges, webhook events, internal orders, and the bank statement. Report paid-without-order, order-without-payment, amount differences, and pending items older than a threshold. Post to the ledger following [financial-ledger-and-audit-trail](../financial-ledger-and-audit-trail/SKILL.md).
6. Test in the sandbox: paid, expired, duplicated, late, and out-of-order notifications, partial and full refunds, a webhook outage with recovery by polling, and a boleto paid after due date. Store personal data and tax IDs with minimum retention and mask them in logs.

## Deliverables

Deliver the charge and webhook flow, state machine, stored identifiers, refund and expiration rules, reconciliation report with owners, test evidence, and the list of pending production checks.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

A store releases an order only when the Pix webhook confirms the exact amount for the charge ID. If the webhook is lost, a job queries pending charges every few minutes, and the nightly reconciliation compares the bank statement with paid orders and lists any difference for the finance team.

## Related skills

- [payment-checkout-integration](../payment-checkout-integration/SKILL.md) for card checkout and the shared payment patterns.
- [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md) for safe retries and reconciling state with an external provider.
- [cross-system-data-reconciliation](../cross-system-data-reconciliation/SKILL.md) for comparing records between systems.
- [financial-ledger-and-audit-trail](../financial-ledger-and-audit-trail/SKILL.md) for posting confirmed payments and refunds.
- [electronic-invoicing-and-tax-compliance](../electronic-invoicing-and-tax-compliance/SKILL.md) for issuing the invoice after confirmation.

In a partial installation, apply the equivalent minimum checks and record any pending work.
