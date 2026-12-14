---
name: marketplace-seller-payouts
description: "Use when implementing multi-seller allocation, commissions, payout eligibility, and settlement reconciliation. Use para implementar rateios entre vendedores, comissões, elegibilidade e conciliação de repasses."
---

# Marketplace seller payouts

## Part 1 — Review and planning

Identify provider accounts, seller associations, currencies, funds availability, fee ownership and payout schedules. Define split and rounding rules and treatment for taxes, refunds, disputes, reserves and negative balances. In read-only mode, deliver the allocation and settlement contract.

## Part 2 — Implementation and validation

1. Persist a versioned allocation per order line. Record seller liabilities, fees and adjustments with the existing ledger. Ensure allocations and retained amounts reconcile to the source transaction in the same currency and apply deterministic rounding.
2. Compute eligible payouts from settled balances and authorized reserves. Create one provider operation per stable payout key and prevent concurrent consumption of the same balance. Reconcile ambiguous requests and duplicate notifications before retries. Restrict real payouts to authorized operations.
3. Reconcile payout batches to provider statements and seller balances. Post post-payout refunds and disputes as explicit adjustments under the agreed policy. Test multi-seller splits, rounding, failed payouts, repeated events, and disputes after settlement. Deliver allocation rules, ledger mapping, reconciliation results and test evidence.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Split one order between two sellers and reconcile a partial refund for one seller after payout without adjusting the other balance.

- [financial-ledger-and-audit-trail](../financial-ledger-and-audit-trail/SKILL.md)
- [payment-disputes-and-chargebacks](../payment-disputes-and-chargebacks/SKILL.md)

In a partial installation, use equivalent checks and record pending items.
