---
name: zero-downtime-schema-migrations
description: Use when reviewing, implementing, or rehearsing schema changes for databases serving live traffic and mixed application versions. Use também para revisar, planejar ou executar migrações de esquema sem downtime com tráfego ativo.
---

# Zero-downtime schema migrations

Plan changes that are compatible with live traffic and simultaneous versions. Confirm through a rehearsal that the strategy meets the service's window and limits.

**Execution mode:** for review or audit requests, stay in read-only mode (no file edits, CI changes, deployments or environment changes) and deliver only a diagnosis and a prioritized plan. Move to implementation mode only when the request explicitly authorizes changes.

## 1. Review the plan

- Identify the engine, version, topology, tables, indexes, volume, write rate, long transactions and consumers. Include workers, jobs, scripts and replicas. Consult the version's documentation to check locks, table rewrites, online DDL options and effects on replication.
- Document the expand, transition and remove sequence. For each step, verify that the old and new versions are compatible with the current schema, including rollback. Preserve migrations already applied and use [orm-schema-validation](../orm-schema-validation/SKILL.md) to confirm the expected schema.
- Define limits for locks, latency, replication lag and disk usage. Record the conditions to advance, pause and recover. Identify irreversible operations and confirm authorization before applying them. If the platform cannot sustain the limits, record the need for another strategy or window.

## 2. Implement in stages

1. **Expand.** Add the structure with compatible behavior. Use online or concurrent features when supported and also verify the phases in which the operation takes locks.
2. **Transition.** Deploy code compatible with both structures when applicable. Move reads or writes in stages. When there are two representations, define the source of truth, consistency and the strategy for conflicts.
3. **Backfill.** Complete the data in resumable, idempotent batches. Use checkpoints and conditions that protect concurrent writes. Control the rate and batch size according to latency, locks and replica lag. Revalidate invariants after the load.
4. **Remove.** Wait for the old consumers to be retired and the required rollback window to close. After confirming there are no dependencies, apply constraints or remove obsolete structures with the relevant authorization.

## 3. Rehearse, verify and deliver

- In an authorized environment with representative data and load, test the old and new versions, concurrent writes, lock timeout, replica lag, partial failure, resumption and per-step rollback. Distinguish what was measured in a rehearsal from what was verified on the real target.
- Record the duration of the DDL and the backfill, the pressure on the database and replicas and the behavior of the main flow. In case of an indeterminate result, check the catalog, the migration history and the checkpoints before repeating.
- Deliver code, migrations, deploy steps, results and pending items, reporting risks and findings in the minimal schema `Severity | Origin | Evidence | Applicability/State | Recommended action`. Tie the criteria to the [release review](../release-readiness-review/SKILL.md). If there is an authorized production run, check the revision and the service's health after each step. In partial installations, if a referenced sibling skill is not installed locally, apply the equivalent minimal check and record what was left out of scope or pending instead of failing.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To add a required column, first create it as nullable. Deploy the write of the new field and backfill the old records in batches without overwriting values written by the application. Check that all active writers fill the field and that no nulls remain before validating the constraint through the database's mechanism.

## Related skills

- [migration-risk-classification](../migration-risk-classification/SKILL.md) to classify the risk of each migration.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
