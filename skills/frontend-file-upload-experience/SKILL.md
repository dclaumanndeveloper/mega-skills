---
name: frontend-file-upload-experience
description: "Use when building client-side file selection, previews, per-file progress, cancellation, and upload recovery. Use para implementar seleção de arquivos, prévia, progresso individual, cancelamento e retomada de uploads na interface."
---

# Frontend file upload experience

## Part 1 — Review and planning

Map allowed files, limits, pickers, transport contracts, and which uploads support resuming. Define the lifecycle of each file and the meaning of upload completion versus server acceptance. In read-only mode, deliver the interaction and state plan.

## Part 2 — Implementation and validation

1. Provide an accessible file input and optional drop area. Validate obvious issues early while keeping server validation authoritative. Show names, sizes, actionable errors and previews where appropriate. Release preview object URLs on removal and cleanup.
2. Track files by stable ID with queued, uploading, processing, complete, failed, and canceled states. Bound concurrency and show progress only when the transport reports it. Support cancel and retry individually. Resume only from a provider-confirmed offset or part list and reconcile uncertain results before retrying.
3. Preserve completed attachments and prevent stale attempts from overwriting current state. Clear account-scoped state on sign-out and respect server cleanup. Test mixed outcomes, expired sessions, cancellation races, retry after disconnect, and keyboard access. Deliver the implementation, state rules, and test evidence.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Upload five attachments, cancel one, retry only the failed file, and verify the three completed attachments remain available.

- [file-upload-and-object-storage](../file-upload-and-object-storage/SKILL.md)

In a partial installation, apply equivalent checks and record pending items.
