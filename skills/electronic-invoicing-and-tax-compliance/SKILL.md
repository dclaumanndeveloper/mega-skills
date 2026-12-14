---
name: electronic-invoicing-and-tax-compliance
description: "Use when designing, implementing, or reviewing electronic invoice issuance and tax calculation for sales and services, including tax rules, document signing, authority submission, cancellation and correction, and record retention. Use para projetar, implementar ou revisar a emissão de documentos fiscais eletrônicos e o cálculo de impostos: regras tributárias, assinatura, envio à autoridade, cancelamento e correção e guarda."
---

# Electronic invoicing and tax calculation

This skill covers tax document issuance and compliance for goods and services, including Brazil's NF-e and NFS-e and equivalents elsewhere. See [financial-ledger-and-audit-trail](../financial-ledger-and-audit-trail/SKILL.md) for posting, [payment-checkout-integration](../payment-checkout-integration/SKILL.md) for checkout, [subscription-billing](../subscription-billing/SKILL.md) for recurring billing, and [monetary-data-and-currency-conversion](../monetary-data-and-currency-conversion/SKILL.md) for amounts and rounding. Tax rules vary by jurisdiction and date. Identify decisions that require review by an accountant or tax lawyer.

## Part 1 — Review and planning

1. Identify what is being invoiced, the issuer, the buyer type, the jurisdictions, and the issuer's tax regime. Map the business event and the moment the obligation arises for each document.
2. Map applicable taxes, rates, tax bases, exemptions, withholding, and item and transaction classification codes. Record each rule's source and effective date so historical calculations can be reproduced.
3. Map direct authority submission or provider integration, document formats, issuer certificates, test and production environments, limits, deadlines, and contingency when the authority is unavailable.
4. Define deadlines and conditions for cancellation, correction notices, returns, supplementary invoices, and voiding unused numbers.
5. Define how long and in what format to retain originals and authorization evidence, with controlled access and recovery.

In **read-only mode**, deliver the rule map and findings as `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Keep tax rules in versioned, effective-dated data so they can be updated independently of deployment and used to reproduce historical calculations.
2. Calculate in integer minor units, document rounding per tax, and compare results against accountant-validated reference cases before production issuance.
3. Make issuance idempotent, with at most one document per order for the issuance flow, using [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md). Persist pending, authorized, rejected, and cancelled states. Query the authority or provider to resolve uncertain responses before attempting issuance again.
4. Protect certificates and credentials as described in [secrets-and-credential-management](../secrets-and-credential-management/SKILL.md). Configure rotation and expiry alerts. Validate registration data before submission and show clear rejection explanations.
5. Reconcile authorized documents with orders and payments periodically and alert on discrepancies.
6. In the test environment, cover issuance, invalid-data rejection, contingency, cancellation within and outside the deadline, corrections, rounding, multiple items and taxes, and issuance recovery after a network error.

## Delivery

Deliver the rule map with sources and effective dates, issuance and event workflows, tests using professionally validated reference cases, retention policy, rejection and expiry monitoring, and open tax questions.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a physical goods store, issue the invoice after confirming payment using a per-order idempotency key. Calculate taxes from versioned tables, cover invalid registration data in tests, and retain the authorized document for the legal period.

## Related skills

- [financial-ledger-and-audit-trail](../financial-ledger-and-audit-trail/SKILL.md) for accounting entries.
- [payment-checkout-integration](../payment-checkout-integration/SKILL.md) for the payment event that triggers issuance.
- [data-retention-lifecycle](../data-retention-lifecycle/SKILL.md) for retention and disposal.
- [pix-and-boleto-payments](../pix-and-boleto-payments/SKILL.md) for confirming Pix and boleto payments before issuing the invoice.

In a partial installation, apply equivalent minimum checks and record open items.
