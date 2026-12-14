---
name: real-time-collaborative-editing
description: "Use when designing or reviewing multi-user simultaneous editing of shared documents or state, including conflict resolution (CRDT or operational transformation), presence, and undo. Use ao projetar ou revisar a edição simultânea por vários usuários de documentos ou estado compartilhado: resolução de conflitos (CRDT ou OT), presença e desfazer."
---

# Real-time collaborative editing

This skill covers **concurrent editing semantics**. See [realtime-updates-and-streaming](../realtime-updates-and-streaming/SKILL.md) for WebSocket or SSE transport and [offline-first-and-data-sync](../offline-first-and-data-sync/SKILL.md) for single-user offline editing. For simple record fields, checking the expected version and rejecting conflicts is sufficient.

## Part 1 — Reading and planning

1. Identify what people will edit together, such as text, ordered lists, trees, boards, spreadsheets, or form fields. Define concurrency, document size, offline support, and relevant conflicts such as two people rewriting the same paragraph.
2. Choose a convergence model that fits the data. Consider a CRDT for convergence without a central server and offline editing, or operational transformation with a server that orders operations. Evaluate mature libraries before implementing an algorithm. Document memory, history, and migration costs.
3. Define whether edits preserve intent or use last-write-wins, how concurrent deletions behave, how large history can grow, and how permissions apply to parts of a document. Map authentication and access revocation during a session.
4. Deliver the data model, convergence strategy, synchronization protocol, and acceptance criteria.

## Part 2 — Implementation and testing

1. Persist state and required history, compact it according to policy, and version the format to support migration without losing pending edits.
2. Keep presence data such as cursors, selections, and online status ephemeral and outside the document. Set an expiration and store only necessary personal data.
3. Define per-user undo that preserves other people's edits and provide a way to restore earlier versions.
4. Authorize each operation on the server and impose rate and size limits to prevent abuse. Handle reconnection, resumption from the last confirmed state, and clients returning after long periods offline.
5. Test convergence with many simulated editors, randomized ordering and delays, network partitions, offline edits replayed after reconnection, and concurrent deletions. Assert that all replicas end in the same state.

## Deliverables

Deliver the selected model and rationale, changes, convergence tests with reproducible seeds, measured document size and user limits, and the recovery procedure for a corrupted document.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a shared notes editor, use a CRDT library for text and keep cursors as ephemeral presence data. Limit undo to the current user's edits and test five simulated clients editing the same paragraph on an unstable network.

## Related skills

- [realtime-updates-and-streaming](../realtime-updates-and-streaming/SKILL.md) for transport and connection resumption.
- [offline-first-and-data-sync](../offline-first-and-data-sync/SKILL.md) for single-user offline editing.
- [authorization-and-tenant-isolation](../authorization-and-tenant-isolation/SKILL.md) for document and section permissions.

In a partial installation, apply the equivalent minimum checks and record any pending work.
