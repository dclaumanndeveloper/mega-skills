---
name: product-catalog-and-variants
description: "Use when designing product catalogs, SKU variants, bundles, and publication across sales channels. Use para modelar catálogos de produtos, variantes de SKU, kits e publicação por canais."
---

# Product catalogs and variants

## Part 1 — Review and planning

Inventory product families, sellable SKUs, attributes, bundle components, and existing channel identifiers. Determine field ownership, allowed combinations, units and publication requirements. In read-only mode, deliver the model and channel compatibility matrix.

## Part 2 — Implementation and validation

1. Give products and SKUs stable identities and define uniqueness for normalized attribute combinations. Model bundle composition and quantity explicitly. Reference stock via SKU identity and preserve historical order details using the order's recorded description and version.
2. Separate draft, active, and retired sellable items and track publication per channel. Validate channel fields, reconcile mapping and delivery by version, and prevent stale publications from bringing back retired SKUs. Preserve read access to historical records for authorized consumers.
3. Test duplicate variant combinations, changing a bundle, partial publication failure, out-of-order delivery, and retirement of a SKU referenced by older orders. Deliver schema, publication flow, migration or compatibility decisions, and test evidence.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Retire a size variant from two storefronts and verify that new orders cannot use it while old order lines remain readable.

- [inventory-and-stock-reservations](../inventory-and-stock-reservations/SKILL.md)
- [order-fulfillment-and-shipment-tracking](../order-fulfillment-and-shipment-tracking/SKILL.md)

In a partial installation, use equivalent checks and record pending items.
