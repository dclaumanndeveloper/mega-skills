---
name: interactive-data-tables-and-grids
description: "Use when implementing interactive record tables with server pagination, cross-page selection, inline editing, and bulk actions. Use para implementar tabelas interativas com paginação no servidor, seleção entre páginas, edição em linha e ações em lote."
---

# Interactive data tables and grids

## Part 1 — Review and planning

Identify the record key, query contract, available totals, required columns, and row permissions. Decide whether users need a native table with controls or a grid with cell navigation. Specify what selection means after paging, filtering, or refreshing. In read-only mode, deliver the column and interaction contract without editing code.

## Part 2 — Implementation and validation

1. Reuse the application's data fetching and component primitives. Keep sortable headers accessible and synchronize filters and sorting with the URL when shareable. Use stable row keys, deterministic sorting with a tie-breaker, and discard responses for stale queries.
2. Show whether bulk selection covers explicit IDs or all records matching a filter. Freeze or invalidate the selection when filters change. Confirm consequential actions with an explicit scope and enforce permissions on the server. Track per-row outcomes, retry only unresolved work after reconciliation, and retain user edits on conflict.
3. Validate keyboard and assistive navigation, narrow layouts, cross-page selection, out-of-order responses, concurrent edits, and partial bulk failures. Measure large datasets before adding virtualization and verify focus when rows are recycled. Deliver the implementation, interaction rules, and test evidence.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Select all unpaid invoices matching a filter and verify that changing the filter cannot silently change the recipient set of a bulk action.

## Related skill

- [frontend-state-and-data-fetching](../frontend-state-and-data-fetching/SKILL.md)

In a partial installation, apply equivalent minimum checks and record pending items.
