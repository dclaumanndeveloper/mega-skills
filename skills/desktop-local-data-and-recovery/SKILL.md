---
name: desktop-local-data-and-recovery
description: "Use when designing or repairing persistent data in installed desktop apps, including embedded SQLite, user documents, per-user settings, interrupted migrations, disk-full writes, and local restore. Use para projetar ou corrigir dados locais em apps desktop, incluindo SQLite embarcado, documentos, configurações, migrações interrompidas e restauração."
---

# Desktop local data and recovery

## Part 1 — Reading and assessment

1. Inventory authoritative documents, embedded stores, settings, and rebuildable caches. Record filesystem paths, per-user isolation, permissions, schema versions, supported upgrade paths, and every writer, including background processes and concurrent app instances.
2. Map the boundary of each save, migration, backup, and restore. Identify what users can lose at each interruption point and how they learn whether a change was saved. Define acceptable data loss and how older binaries respond to newer formats.
3. For read-only requests, deliver findings as `Severity | Source | Evidence | Applicability/Status | Recommended action`. Use disposable copies for validation and record untested storage or OS combinations.

## Part 2 — Implementation and verification

1. Use toolkit or OS conventions for per-user paths and permissions. For a document save, stage a temporary file on the same filesystem, flush as required by the durability target, and use the platform's atomic replacement primitive where supported. Check each result, keep the prior data if replacement fails, and clear the unsaved state only after success. Surface disk-full and permission errors with a retry or save-as path.
2. For embedded databases, group related writes in transactions and use supported locking. Prevent application instances from writing during a schema change, then re-read the schema version under the migration lock. Commit transactional schema changes and the version marker together. For nontransactional steps, use a staged copy or resumable steps with durable progress and verified recovery. Reject unsupported newer formats without writing to them.
3. Create a consistent pre-migration backup using the engine's supported snapshot mechanism. For active SQLite databases, use the online backup API or an equivalent consistent snapshot, including committed data in the WAL. Verify restore to a separate path with integrity checks and app-level reads before replacing anything. Preserve the failed store for diagnosis and account for edits made since the snapshot before an authorized restore.
4. On supported installed builds, simulate termination before and after the commit or replacement boundary, disk exhaustion, concurrent access, and a corrupt or incompatible backup. Reopen through the app and verify the schema, representative records, and the availability of unsaved edits where applicable. Confirm retries do not duplicate changes and that recovery never silently initializes an empty store over an existing one.

## Deliverables

Deliver the storage inventory, compatibility rules, implemented safeguards, and evidence for each failure and recovery case. Use [Desktop release and distribution](../desktop-release-and-distribution/SKILL.md) for release promotion and [Backup and recovery](../backup-and-recovery/SKILL.md) for broader backup validation. In a partial installation, apply equivalent minimum checks and record pending work.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Take a verified snapshot of a SQLite store with committed rows in WAL mode. Terminate the test app during a migration, then restart with the same test profile. Verify that the prior schema and data remain consistent or that the committed migration is detected and skipped. Restore the snapshot into a separate profile and verify that the app can open the expected records.
