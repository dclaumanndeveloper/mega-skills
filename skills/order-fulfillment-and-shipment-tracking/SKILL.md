---
name: order-fulfillment-and-shipment-tracking
description: "Use when implementing order fulfillment, split shipments, carrier labels, and package tracking with partial deliveries. Use para implementar expedição, remessas divididas, etiquetas de transportadora e rastreamento com entregas parciais."
---

# Order fulfillment and shipment tracking

## Part 1 — Review and planning

1. Map orders, line quantities, allocated stock, fulfillment locations, packages, and carrier references. Define when orders split, how quantities map to packages, and who owns each state from picking through delivery. Use [inventory-and-stock-reservations](../inventory-and-stock-reservations/SKILL.md) for allocation and stock movements.
2. Distinguish label creation, handoff, transit, delivery, cancellation, and carrier exceptions. Define order status from package states and required quantities, including partial delivery. In read-only mode, deliver the fulfillment contract and exception matrix.

## Part 2 — Implementation and validation

1. Create shipments and labels with stable operation keys. If a carrier call times out after submission, query by carrier or merchant reference before retrying. Persist each package's tracking identifier and associated quantities. Do not mark a package shipped solely because a label exists.
2. Verify carrier notifications, retain the provider event reference, and deduplicate by carrier account and event ID. Normalize provider statuses using a versioned mapping. Reconcile late, missing, or conflicting events with the carrier. Apply authorized corrections explicitly and preserve the raw event history.
3. Recompute the order status from package outcomes and remaining quantities. Handle cancellation before dispatch separately from carrier intercepts after handoff. Publish customer status updates idempotently and keep addresses and tracking details within authorized views.
4. Test split orders, duplicate label requests, timeouts, duplicate or out-of-order events, delivery exceptions, and canceled packages. Verify customer-visible status and quantities against the carrier and warehouse records. Deliver the workflow, mapping, reconciliation procedure, and test evidence.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Split an order into two packages. Deliver one and process an older transit event for the other. The order stays partially delivered until all required items are confirmed delivered.

In a partial installation, use equivalent inventory checks and record pending integrations.

See [order-returns-and-exchanges](../order-returns-and-exchanges/SKILL.md).
