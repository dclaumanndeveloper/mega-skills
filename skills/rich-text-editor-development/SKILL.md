---
name: rich-text-editor-development
description: "Use when building rich text editors with structured documents, safe paste, and editing history. Use para implementar editores de texto rico com documentos estruturados, colagem segura e histórico."
---

# Rich text editor development

## Part 1 — Review and planning

Inventory supported marks, blocks, and attachments. Define the authoritative document format, compatibility with stored revisions, and paste rules. In read-only mode, deliver the schema and implementation plan.

## Part 2 — Implementation and validation

Reuse a maintained editor and its transaction and history primitives. Keep toolbars accessible and preserve selection and IME composition. Parse pasted HTML as untrusted input, retain only supported nodes and safe URLs, and validate persisted content at the server boundary. Version the schema and verify older documents retain their meaning after load and save. Test paste, undo and redo, keyboard, IME, reload, and conflicts on save. Deliver the implementation and evidence.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Paste a formatted checklist, undo the paste, type with an IME, and reopen a saved document from the previous schema.

- [complex-forms-and-multistep-flows](../complex-forms-and-multistep-flows/SKILL.md)

In a partial installation, run equivalent checks and record pending work.
