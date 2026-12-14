---
name: lakehouse-table-maintenance
description: "Use when maintaining lakehouse tables with small files, compaction, or snapshot and file retention. Use ao planejar compactação e expiração segura em tabelas Iceberg ou Delta Lake."
---

# Lakehouse table maintenance

## Part 1 — Review and diagnosis

1. Identify the table format, catalog, engine versions, and supported operations. Map writers, long-running readers, streams, checkpoints, and historical queries. Measure file sizes and counts, latency, read cost, and metadata growth.
2. Select partitions and compaction criteria based on observed workloads. Set minimum retention based on in-flight transactions, reader lag and recovery, historical queries, and applicable policies. Record snapshots or references that need protection and who uses them.
3. Distinguish file rewrites, version expiration, and physical deletion. Identify guarantees provided by the format and those that depend on the engine. In read-only mode, deliver the inventory, candidates, and validation plan.

## Part 2 — Implementation and validation

1. Use native operations compatible with readers. Compact a subset in a test environment and compare the same logical slice before and after. Verify counts, keys, metrics, and deletes. With concurrent writes, confirm that publishing uses the format's transaction controls. On conflict, recheck the current version before retrying.
2. Test ingestion during compaction, long queries, and stream recovery from relevant checkpoints. Confirm new writes and deletes are preserved and readers do not treat physical rewrites as new facts. Measure file counts, latency, cost, and impact on ingestion lag.
3. Before expiring versions or deleting files, check current retention, protected references, and consumer recovery. List candidates when dry run is available and verify the authorized scope. For Iceberg, account for references and native expiration and cleanup operations. For Delta Lake, verify log and file retention for the version and consumers. Preserve resources whose references cannot be verified. Use `data-retention-lifecycle` for retention rules and `backup-and-recovery` when independent restoration is required.
4. Record versions, partitions, and results. Recheck protected queries and checkpoints after authorized operations. Document rollback options while files still exist and recovery steps after physical deletion prevents rollback.

Deliver the diagnosis, compaction and expiration policy, drill results, and pending or completed operations.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

When a table accumulates thousands of small files, schedule compaction outside peak hours and expire snapshots within retention rules. Verify that reads and required history remain intact.
