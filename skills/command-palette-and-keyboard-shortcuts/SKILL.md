---
name: command-palette-and-keyboard-shortcuts
description: "Use when building a searchable command palette or contextual keyboard shortcuts. Use para implementar paletas pesquisáveis de comandos ou atalhos de teclado contextualizados."
---

# Command palettes and keyboard shortcuts

## Part 1 — Review and planning

Inventory commands, scopes, permissions, and existing browser, system, and application shortcuts. Decide which commands appear in each context and how users discover them. In read-only mode, deliver a command and conflict matrix.

## Part 2 — Implementation and validation

Reuse action handlers and enforce permissions when executing them. Implement a searchable palette with an accessible dialog and result navigation. Open with a visible control as well as an optional shortcut, handle Escape and focus restoration, and avoid intercepting typing, IME composition, or native shortcuts. Use explicit priorities for conflicts and keep consequential confirmations. Test keyboard, screen reader announcements, permissions, conflicts, and actions during route changes. Deliver the implementation, shortcut map, and evidence.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Open a palette from a dashboard, search for an invoice by keyboard, and verify the shortcut does not interrupt text entry and Escape restores focus.

- [accessibility-audit-and-remediation](../accessibility-audit-and-remediation/SKILL.md)

In a partial installation, run equivalent checks and record pending work.
