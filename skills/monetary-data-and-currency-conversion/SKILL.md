---
name: monetary-data-and-currency-conversion
description: "Use when standardizing money types, exchange rates, rounding, allocations, or reproducible currency conversion across systems. Use para padronizar valores monetários, câmbio, arredondamento, rateios e conversões reproduzíveis entre sistemas."
---

# Monetary amounts, exchange rates, and rounding

## Part 1 — Review and diagnosis

1. Map where each amount originates and where it is calculated, stored, serialized, and displayed. Distinguish source, charge, settlement, and reporting currencies. Confirm currency codes, scales, and provider exceptions per operation. Identify mixed currencies, amounts without units, and floating-point fields.
2. Define a policy per operation. Record the quote source, currency pair direction, effective time, validity, and how to handle missing or expired quotes, holidays, and revisions. Keep transaction exchange rates separate from reporting rates.
3. Document intermediate precision, rounding mode, and when rounding occurs. Identify requirements per line item, tax, total, or payment method. Define how to distribute allocation residuals and which policies apply to full and partial refunds.

In **read-only mode**, deliver the inventory, policy matrix, and proposed tests. Record findings as `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Standardize the representation as amount and currency. Use integer minor units or exact decimals with an explicit scale. Preserve precision in APIs and clients, validate bounds, and reject direct addition or comparison across currencies. During migration, interpret legacy values using verified units and flag ambiguous ones.
2. Centralize conversion under the operation's policy. Preserve source and destination amounts and currencies, rate, direction, provider, quote reference or version, effective time, and rounding rule. Retain sufficient intermediate precision and round at the defined step. When required, calculate and record each conversion leg. Handle missing quotes explicitly and reproduce historical amounts using recorded inputs.
3. Allocate amounts in the applicable minor unit. Distribute residuals deterministically and break ties with a stable identifier. Verify that allocations sum exactly to the total and respect line limits. For refunds, persist actual amounts and use the original rate, a new rate, or provider amounts as required by the contract. Define who absorbs any residual difference.
4. For partial refunds, validate available balances atomically in each currency constrained by the contract. Reserve the amount while the outcome is pending and retry with the same identity. Check provider status before releasing the reservation or resending if the result is uncertain.
5. Test currencies with zero and three decimal places, positive and negative rounding ties, numeric bounds, reverse rate direction, expired and missing quotes, allocations with reordered items, and concurrent refunds. Confirm that identical inputs reproduce identical amounts and that cumulative refunds and residuals respect contractual limits.

## Delivery and limits

Deliver the policy matrix, updated types and contracts, conversion or allocation changes, and test evidence. Record exceptions, open decisions, and differences in precision between systems.

See `../financial-ledger-and-audit-trail/SKILL.md` for ledger entries and `../cross-system-data-reconciliation/SKILL.md` for reconciliation. In a partial installation, use equivalent project contracts and procedures.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To add amounts in two currencies, store each amount in minor units with its currency, convert using a recorded and dated exchange rate, specify rounding, and test that the allocation preserves the total.
