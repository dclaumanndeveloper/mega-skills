---
name: accessible-drag-and-drop
description: "Use when implementing accessible drag and drop or reordering items with keyboard, touch, and pointer alternatives. Use para implementar arrastar e soltar ou reordenar itens com alternativas de teclado, toque e ponteiro."
---

# Accessible drag and drop

## Part 1 — Review and planning

Map movable items, allowed destinations, persistence, and who may move each item. Define equivalent commands that require neither dragging nor precise pointer movement. In read-only mode, deliver the interaction and validation plan.

## Part 2 — Implementation and validation

1. Reuse existing controls or a maintained library. Offer click or tap commands and keyboard access, with clear labels, visible focus, and status announcements for selection, movement, and cancellation. Keep focus on the moved item or an appropriate fallback.
2. Persist moves using stable IDs and consistent ordering. Validate permissions and constraints on the server. If an optimistic move fails, restore or reload authoritative order and announce the outcome. Cancel interrupted interactions without committing unintended changes.
3. Test mouse, touch, keyboard and assistive technology, including scrolling, invalid targets, cancellation, and concurrent updates. Deliver the implementation, interaction rules, and evidence.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Move a card between columns with a menu and a keyboard; verify focus and the announcement after a rejected update.

## Related skill

- [accessibility-audit-and-remediation](../accessibility-audit-and-remediation/SKILL.md)

In a partial installation, run equivalent checks and record pending work.
