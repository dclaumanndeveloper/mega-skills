---
name: inventory-and-stock-reservations
description: "Use when managing stock balances by location and implementing reservations, expiration, cancellations, or inventory transfers. Use para gerir estoque por local e implementar reservas, expiração, cancelamentos e transferências."
---

# Inventory and stock reservations

## Part 1 — Review and planning

1. Identify authoritative stock by SKU, location, and unit. Map receipts, shipments, adjustments, transfers, returns, and reservations. Define on-hand, held, committed, unavailable, and available-to-promise quantities and clarify when each changes.
2. Define reservation identity, expiry clock, and transitions for holding, confirming, releasing, and fulfilling stock. Agree on how to handle payment confirmation after expiration and partial fulfillment. In read-only mode, deliver the balance and state model with reconciliation requirements.

## Part 2 — Implementation and validation

1. Reserve stock with an atomic capacity check and state update. Use stable IDs and idempotent transitions. Derive cached availability from authoritative data and confirm capacity against the source of truth when reserving.
2. Resolve competing confirmation and expiration with a conditional transition. Handle retries and uncertain payment outcomes using [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md). Release each reservation once and apply the agreed late-payment policy.
3. Record auditable movements. Track stock in transit separately until receipt, prevent double availability, and reconcile balances with warehouse movements and open reservations. Record discrepancies and approved corrective movements.
4. Verify concurrent requests for the last unit, repeated events, payment after expiry, partial cancellation, and interrupted transfers. Confirm each location's balances and validate reconciliation with representative data. Deliver the implementation, reservation rules, movement and balance mappings, and test evidence.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Run two checkouts for the last unit at one warehouse. Verify that one hold succeeds and that expiring it restores exactly one available unit.

In a partial installation, use equivalent reconciliation checks and report any gaps.

See [order-fulfillment-and-shipment-tracking](../order-fulfillment-and-shipment-tracking/SKILL.md).

See [product-catalog-and-variants](../product-catalog-and-variants/SKILL.md).
