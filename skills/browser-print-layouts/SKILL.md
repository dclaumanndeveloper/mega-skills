---
name: browser-print-layouts
description: "Use when implementing print styles and record selection for browser printing. Use para implementar estilos de impressão e selecionar registros a imprimir no navegador."
---

# Browser print layouts

## Part 1 — Review and planning

Identify print targets, selected records, paper sizes, and information the printed artifact must retain. Define whether the scope is a page, selected rows, or filtered results. In read-only mode, deliver the scope and layout plan.

## Part 2 — Implementation and validation

Use print styles to remove controls, preserve useful headings and context, and manage margins and page breaks. Use semantic table headers and verify repeating headers where supported. Load and authorize the intended records before printing, including when the interactive view is paginated or virtualized. Bound large jobs and surface load failures before opening the print dialog. Check print previews for representative browsers, narrow or long content, multiple pages and record counts. Deliver the styles, scope behavior, and preview evidence.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Print selected invoices spread across two pages of a table and verify the preview contains each selected invoice exactly once.

- [interactive-data-tables-and-grids](../interactive-data-tables-and-grids/SKILL.md)

In a partial installation, run equivalent checks and record pending work.
