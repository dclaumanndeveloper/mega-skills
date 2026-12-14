---
name: historical-data-backfill
description: "Use when a data pipeline needs to fill historical gaps or recompute past periods while regular ingestion continues. Use ao planejar ou executar backfill de dados históricos."
---

# Controlled historical data backfill

## Part 1 — Reading and assessment

1. Define the reason, time ranges, partitions, sources, and consumers. Distinguish event time from ingestion time. Check source retention, gaps, corrections, and deletions, and identify which version of the rules applies to recomputation.
2. Record the logical read point, such as a supported snapshot or watermark. Identify partitions still receiving changes and how to distinguish new data from results computed from the earlier read. Set the capacity budget, allowable delay for ongoing ingestion, acceptance criteria, and stop conditions.
3. Choose a pilot slice. Plan how to validate isolated output, identify each run and partition, resume after failure, and publish without losing changes made during processing. If historical data is incomplete, report coverage and identify what cannot be reconstructed. In read-only mode, deliver the plan and available evidence.

## Part 2 — Implementation and validation

1. Run the selected slice in isolated storage with the same contract as the destination. Record sources, versions, read point, attempts, and checkpoints. Mark a partition complete only after persisting and verifying its output. On resumption, confirm actual state before repeating work. Use stable record and partition identities to prevent duplicates.
2. Compare output against the source at the same logical point and within the same slice. Verify keys, counts, measures, and invariants, including deletions. Use `data-quality-validation` for tests and `cross-system-data-reconciliation` when validation spans systems. Pause or throttle the backfill if it exceeds limits for ongoing ingestion.
3. Publish only the authorized and validated slice through the destination's transactional or versioned mechanism. For partitions changed since the read point, apply subsequent updates and deletions before cutover or use conditional writes that preserve newer records. If writer precedence cannot be enforced, keep output isolated until the conflict is resolved.
4. Test failure mid-batch, resumption, repeating the same partition, and late writes during the backfill. Verify consistency for ongoing ingestion and consumers. Before rolling back a publication, account for writes accepted since it was published. Record published slices, discrepancies, and reports that may need refreshing.

Deliver the run manifest, historical coverage, reconciliation results, and publication, resumption, and rollback procedures.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To recompute three months of a metric while daily ingestion continues, process partitions in resumable batches, isolate backfill writes from production, and compare output with the source before publishing.

## Related skills

- [data-pipeline-orchestration](../data-pipeline-orchestration/SKILL.md) for coordinating pipeline execution.
- [incremental-analytics-transformations](../incremental-analytics-transformations/SKILL.md) for maintaining incremental analytics transformations.

In a partial installation, apply the equivalent minimum checks and record any pending work.
