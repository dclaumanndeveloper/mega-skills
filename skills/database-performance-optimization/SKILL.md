---
name: database-performance-optimization
description: Use when diagnosing or improving database performance across relational and NoSQL engines, analyzing query plans, or measuring the impact of database changes. Use também para diagnosticar lentidão em bancos relacionais e NoSQL, analisar planos de consulta e otimizar desempenho.
---

# Database performance optimization

Identify the engine, measure the bottleneck and deliver recommendations or implement improvements according to the authorized scope. Use the version's and the managed service's documentation for engine-specific features.

**Execution mode:** for review or audit requests, stay in read-only mode (no file edits, CI changes, deployments or environment changes) and deliver only a diagnosis and a prioritized plan. Move to implementation mode only when the request explicitly authorizes changes.

## 1. Identify the environment and measure

- Detect the engine and version from the configuration, driver and authorized metadata. Use the URL scheme when available and protect credentials. Identify the environment, topology, limits and dependencies. Confirm conflicting sources before using engine-specific commands.
- Define the representative load. Record the operation, volume, concurrency, parameters, cache state and period. Measure latency, throughput, errors, CPU, memory, I/O, locks or contention and replication lag when available.
- Start with historical metrics, aggregate statistics and estimated or historical plans. Use plans with execution in a test or authorized environment after assessing cost, locks and effects on data. Protect query values, keys and documents in evidence.

## 2. Use the engine's tools

| Engine | Examples of evidence |
| --- | --- |
| PostgreSQL | EXPLAIN, table and index statistics, pg_stat_statements when available |
| MySQL and MariaDB | EXPLAIN, Performance Schema and slow queries when available. Check differences between versions and engines. |
| SQL Server | Estimated plans, Query Store, waits and I/O statistics |
| SQLite | EXPLAIN QUERY PLAN, statistics and locking or checkpoint patterns |
| Oracle and other relational engines | Plans, metrics and interfaces supported by the version and license |
| MongoDB and other document databases | Engine plans, documents examined, indexes and query distribution |
| Redis and other key-value stores | Latency per command, memory, expiry, evictions under pressure and keys with concentrated traffic |
| Cassandra, DynamoDB and other distributed databases | Partition distribution, hot traffic, throttling, consistency and cost |
| Elasticsearch and OpenSearch | Shard metrics, slow queries, JVM pressure and profiling features in an appropriate environment |

For engines outside the table, confirm the data model and consult the official documentation on plans, metrics, indexing and configuration changes. Deliver the diagnosis that is available and state the specific evidence that is missing.

## 3. Recommend or implement

- Correlate the consumption with the operations affected. Assess filters, sorting, selectivity, estimates, scans, indexes and amplified reads or writes. In distributed databases, consider partition keys, traffic distribution and consistency.
- Prioritize changes supported by the measurements. Compare adjustments to the query, index, model, configuration or concurrency. Verify that results are equivalent and the impact on writes, storage, replicas and other operations.
- When implementation is authorized, prepare the changes under version control and test with representative data. Assess locks, required space, compatibility and rollback before applying DDL or changing capacity or configuration in a shared environment. Use online or concurrent variants when the engine, version and load allow it.
- Preserve current data, access and configuration. For schema changes, reuse [orm-schema-remediation](../orm-schema-remediation/SKILL.md) when applicable. For changes that depend on data recovery, consult [backup-and-recovery](../backup-and-recovery/SKILL.md).

## 4. Verify and deliver

Repeat the load under comparable conditions. Record the environment, cause or hypothesis, changes proposed or applied, before and after metrics, side effects and rollback, reporting findings in the minimal schema `Severity | Origin | Evidence | Applicability/State | Recommended action`. Identify measurements and validations pending per environment. In partial installations, if a referenced sibling skill is not installed locally, apply the equivalent minimal check and record what was left out of scope or pending instead of failing.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If a query does many reads to return few records, validate the filters, sorting and cardinality before proposing an index. Test the same query with representative data and compare latency and I/O. Also check the cost on writes and how to revert the change.

## Related skills

- [database-maintenance-and-version-upgrades](../database-maintenance-and-version-upgrades/SKILL.md) for statistics, bloat and maintenance that affect performance.

In a partial installation, apply the equivalent minimal checks and record what remained pending.

See [database-observability-and-alerting](../database-observability-and-alerting/SKILL.md).
