---
name: database-maintenance-and-version-upgrades
description: "Use when planning routine database maintenance (statistics, vacuum, index and table bloat, storage) or an in-place major version upgrade or patch of a database engine, with rehearsal, rollback, and verification. Use para planejar a manutenção rotineira de bancos de dados (estatísticas, vacuum, inchaço de índices e tabelas, armazenamento) ou o upgrade de versão ou patch do motor, com ensaio, reversão e verificação."
---

# Database maintenance and version upgrades

This skill covers **maintaining and upgrading the same database over time**. Use [database-performance-optimization](../database-performance-optimization/SKILL.md) for slow queries, [zero-downtime-schema-migrations](../zero-downtime-schema-migrations/SKILL.md) for schema changes, [database-migration](../database-migration/SKILL.md) for engine or instance changes, [backup-and-recovery](../backup-and-recovery/SKILL.md) for backups and restores, and [database-replication-and-failover](../database-replication-and-failover/SKILL.md) for replicas. Work only on authorized databases and start in a test environment when possible.

## Part 1 — Reading and assessment

1. Identify the engine, version, edition, end-of-support date, topology, data size, low-traffic windows, and dependencies, including applications, extensions, drivers, and backup tools.
2. Measure optimizer statistics age, dead rows, table and index bloat, disk usage and growth, long transactions that prevent cleanup, fragmentation, unused or duplicate indexes, and replication backlogs.
3. Check which routines are automated and which are failing. Review automatic cleanup, reindexing, log rotation, integrity checks, and disk alerts. Assign each routine an owner, schedule, and failure alert.
4. For upgrades, read the release notes and document breaking changes, removed features, changes to optimizer behavior, collation and default settings, and extension, driver, and ORM compatibility. Choose an in-place upgrade, replica switchover, or logical copy.
5. Define the rollback plan and point of no return for each approach, acceptable downtime, and who makes the decision.

In **read-only mode**, report maintenance status, upgrade risks, and findings using `Severity | Source | Evidence | Applicability/Status | Recommended action` and leave the database untouched.

## Part 2 — Implementation and validation

1. Automate routine maintenance appropriate to the engine. Include cleanup and statistics collection, nonblocking reindexing when supported, batched removal of expired data, and disk monitoring with alerts before the limit. Avoid operations that lock tables during active use.
2. Rehearse the upgrade on a recent production copy. Restore the backup, run the procedure, perform integrity and application tests, and compare critical query plans and performance before and after.
3. Update drivers and dependent tools first. Review changed defaults and adjust settings as needed.
4. For production, verify the backup immediately beforehand, communicate the maintenance window, define stop criteria, and monitor metrics. Afterward, refresh statistics, rebuild objects required by the new version, and keep the old environment available throughout the rollback window.
5. Record the procedure, measured timings, and lessons learned. Review the maintenance policy.

## Deliverables

Deliver the maintenance assessment, automated routines and alerts, upgrade plan and rehearsal results, rollback criteria, before-and-after metrics, and outstanding work.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a PostgreSQL version approaching end of support, rehearse the upgrade on a restored backup, update drivers and extensions, compare the plans for the ten heaviest queries, upgrade during a maintenance window with a replica ready for rollback, and refresh statistics afterward.

## Related skills

- [database-migration](../database-migration/SKILL.md) for moving data between instances or engines.
- [database-performance-optimization](../database-performance-optimization/SKILL.md) for slow queries and index tuning.
- [host-and-runtime-patch-management](../host-and-runtime-patch-management/SKILL.md) for the server operating system.

In a partial installation, apply the equivalent minimum checks and record any pending work.
