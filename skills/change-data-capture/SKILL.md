---
name: change-data-capture
description: Use when designing, implementing, or testing continuous database change capture and recovery with snapshots and checkpoints. Use também para avaliar, desenhar, implementar ou testar captura contínua de alterações de dados (CDC), snapshots e checkpoints.
---

# Change data capture (CDC)

**Execution mode:** for review or audit requests, stay in read-only mode (no file edits, CI changes, deployments or environment changes) and deliver only a diagnosis and a prioritized plan. Move to implementation mode only when the request explicitly authorizes changes.

## Assess and design

- Confirm the engine, version, topology, volume, write rate, source of truth, target and tolerated lag. Verify the platform's and the connector's support for log-based capture, snapshots, failover and schema evolution.
- Define keys, operations, transformations, ordering limits and the handling of deletions and key changes. Use minimal access and filter sensitive fields. Size log retention considering the recovery time and the impact on the source.

## Implement capture and resumption

- Tie the snapshot to a consistent capture point. Process concurrent changes without gaps and protect the target from being overwritten by old snapshot records. Persist checkpoints after confirming the effects on the target and advance to the last contiguous position per partition, where applicable.
- Use upserts, deletions and deduplication that are safe under redelivery. Preserve versions or positions when needed to prevent old events from reverting recent state. Document the real guarantees between source, connector and target.
- Version the configuration and transformations. If an incompatible schema blocks processing, preserve the position, pause the affected flow and confirm the fix before resuming. If the required history expires, plan a new consistent copy and reconcile the target.
- Monitor lag, failures, the last position applied, log retention and pressure on the source. Use [read models](../read-models-and-projections/SKILL.md) for derived consumers and [data migration](../database-migration/SKILL.md) when the database is being replaced.

## Test and deliver

- In an authorized environment, test inserts, updates and deletes during and after the copy, restart, failure between write and checkpoint, duplicates, schema change and recovery from expired history. Include failover when relevant.
- Compare source and target at the same logical point using counts, keys and invariants. Record the recovery time, the lag and the impact on the source. Deliver the design, configuration, tests, evidence and resumption steps, reporting findings in the minimal schema `Severity | Origin | Evidence | Applicability/State | Recommended action`. Identify the steps that depend on access or authorization to activate. In partial installations, if a referenced sibling skill is not installed locally, apply the equivalent minimal check and record what was left out of scope or pending instead of failing.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To feed an index from PostgreSQL, obtain a snapshot tied to the capture position. Apply later changes using the document's key and version. Test deletions and restarts and compare the state of the index and the database at the same logical point.

## Related skills

- [lakehouse-table-maintenance](../lakehouse-table-maintenance/SKILL.md) to maintain lakehouse tables fed by changes.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
