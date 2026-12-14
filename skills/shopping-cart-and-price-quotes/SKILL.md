---
name: shopping-cart-and-price-quotes
description: "Use when implementing shopping carts, guest cart merges, price quote expiry, and server-side repricing before checkout. Use para implementar carrinhos, mesclagem após login, validade de cotações e recálculo de valores no servidor antes do checkout."
---

# Shopping carts and price quotes

## Part 1 — Review and planning

1. Identify guest and account cart ownership, line identity, supported currency and channel, and authoritative sources for prices, discounts, taxes, shipping, and availability. Define how matching lines merge and what happens with incompatible or unavailable items.
2. Specify which totals are estimates, when quotes expire, and which changes require explicit reconfirmation. Map the handoff from a cart revision and accepted quote to the payment session. In read-only mode, deliver the ownership, merge, and quote contract.

## Part 2 — Implementation and validation

1. Scope guest carts to authenticated guest sessions or opaque session credentials and enforce ownership at mutation time. Merge the current guest cart into the authenticated account once under an atomic or versioned operation. Preserve compatible lines, apply quantity limits, and report rejected or adjusted items.
2. Compute monetary values from authoritative server data. Issue a versioned quote bound to owner, cart revision, currency, destinations and selected options, with a clear expiration. Revalidate eligibility and availability at checkout. Reuse [inventory-and-stock-reservations](../inventory-and-stock-reservations/SKILL.md) when the flow requires holding units.
3. Return a refreshed quote and show material differences when terms change. Require the user to accept the new total before passing the accepted quote to [payment-checkout-integration](../payment-checkout-integration/SKILL.md). Bind payment session creation to that revision and prevent duplicate sessions on retry.
4. Test repeated merges, concurrent edits, price or stock changes, expired quotes, incompatible currencies and retries at checkout. Deliver the cart and quote contracts, implementation, and test evidence.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Change a price while a guest cart is open. On login, merge compatible lines without duplication, show the updated total, and require confirmation before creating a payment session.

In a partial installation, use equivalent inventory and payment checks and record pending items.
