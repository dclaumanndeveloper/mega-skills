---
name: database-migration
description: Use when moving existing data between database instances or engines, rehearsing a migration, validating copied data, or performing an authorized cutover. Use também para migrar dados entre instâncias ou motores de banco, ensaiar carga, validar paridade e conduzir virada autorizada.
---

# Data migration between databases

Plan, rehearse, and verify the data transfer. Preserve the source and set separate acceptance criteria for cutting over traffic.

## 1. Define scope and strategy

- Identify source and destination, engines and versions, data volume, write rate, dependencies, acceptable downtime, and tolerable data loss. Confirm the environment and authorization for each connection. Protect credentials, dumps, logs, and personal data.
- Inventory tables or collections, keys, dependencies, database objects, permissions, jobs, and consumers. Record what needs conversion, recreation, or application-level validation.
- For the same engine, evaluate native tools, backup and restore, or replication. Confirm version compatibility, extensions, collation, and supported upgrade paths.
- Across engines, map types, precision, nulls, timestamps, Unicode, collation, IDs, constraints, and query semantics. For different data models, define transformations and domain invariants. Test boundary values and record lossy conversions and rejected records.
- Choose between copying with writes paused and taking a consistent initial snapshot followed by change capture. For incremental synchronization, confirm support for inserts, updates, deletes, and schema evolution. Tie the snapshot to a checkpoint and retain the required logs until completion.

## 2. Rehearse and validate

- Set up an isolated destination and run the pipeline with representative data. Measure duration, storage, impact on the source, and lag. Make batches resumable and safe to replay without duplicating effects. Record checkpoints and reconcile rejected records before proceeding.
- Compare source and destination at the same logical point. Check counts by partition or table, sums or normalized hashes where comparable, keys, references, and representative samples. Across engines, compare values after expected transformations. Validate queries, permissions, and application workflows on the destination.
- Test recovery and rollback before the actual migration. Use [backup-and-recovery](../backup-and-recovery/SKILL.md) to validate recoverable backups and [orm-schema-validation](../orm-schema-validation/SKILL.md) when the project uses an ORM.

## 3. Cut over traffic and writes

- Confirm authorization for the environment and window. Record the last consistent point and the conditions for proceeding or aborting. Pause or drain writes and jobs when required. Validate the final checkpoint and reconcile differences before enabling the destination.
- Use a single write source during cutover unless a coexistence protocol has been tested. Redirect consumers in the planned order. Verify integrity, errors, latency, and dependent jobs after cutover.
- If the destination has received writes, preserve and reconcile them before returning the source to service. If reverse synchronization is unavailable, decide in advance how to recover or continue on the destination. Retain the source and backups for the agreed period.

## 4. Deliverables

Deliver mappings, commands or configuration, rehearsal results, parity evidence, accepted differences, checkpoints, measured timings, and cutover and recovery plans. Report which steps were rehearsed or executed and the state of each environment. In a partial installation, use equivalent minimum checks for unavailable related skills and record pending or out-of-scope work.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To move from MySQL to PostgreSQL, test timestamp and numeric conversions before the full load. Validate the copy and apply accumulated changes. Before redirecting writes, confirm parity at the final checkpoint and verify the procedure for reconciling writes received after cutover.

## Related skills

- [database-maintenance-and-version-upgrades](../database-maintenance-and-version-upgrades/SKILL.md) for in-place version upgrades and routine maintenance.

In a partial installation, apply the equivalent minimum checks and record any pending work.
