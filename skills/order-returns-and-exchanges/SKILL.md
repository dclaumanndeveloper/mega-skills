---
name: order-returns-and-exchanges
description: "Use when managing item-level merchandise returns, inspections, exchanges, and authorized refunds. Use para implementar devoluções de mercadorias, inspeções, trocas e estornos autorizados por item."
---

# Order returns and exchanges

## Part 1 — Review and planning

Map return eligibility, policy versions, deadlines, original order lines and packages, and authorized decision-makers. Define states for request, approval, transit, receipt, inspection, settlement and closure. In read-only mode, deliver the state map and quantity rules.

## Part 2 — Implementation and validation

1. Reserve returnable units atomically per order line so overlapping requests cannot exceed delivered quantities. Record reason, condition, and inspection outcome per unit or batch. Keep quarantined items unavailable until disposition is approved.
2. Record restock, repair, disposal, or rejection as authorized movements. For exchanges, reserve the replacement independently and define what happens if it becomes unavailable. For refunds, compute approved amounts from the original payment and line allocation, including discounts and policy-dependent charges. Reconcile uncertain results before retrying.
3. Test partial returns across packages, duplicate receipts, concurrent requests, failed inspection, out-of-stock replacements, and refund timeouts. Verify effects on stock and ledger and deliver evidence, the workflow, and pending exceptions.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Return one item from an order with two packages and verify that only the received and approved item returns to stock and is refunded.

- [order-fulfillment-and-shipment-tracking](../order-fulfillment-and-shipment-tracking/SKILL.md)
- [payment-checkout-integration](../payment-checkout-integration/SKILL.md)

In a partial installation, use equivalent checks and record pending items.
