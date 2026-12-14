---
name: data-warehouse-cost-governance
description: "Use when attributing or controlling warehouse costs for queries, dashboards, teams, or data pipelines. Use ao medir, atribuir e controlar gastos de data warehouses."
---

# Data warehouse cost governance

## Part 1 — Review and diagnosis

1. Identify the platform, billing model, and workload owners. Break down query, provisioned capacity, storage, and transfer costs as applicable. Compare per-job telemetry and billing for the same window and currency. Distinguish observed, estimated, and unattributed costs.
2. Attribute queries and jobs to teams and products using tags, execution accounts, job IDs, or lineage. Document allocation rules for shared capacity and report idle capacity and unattributed usage. Distinguish reduced workload consumption from savings on billed, contracted capacity.
3. Prioritize workloads by spend, frequency, and impact. Record latency, freshness, concurrency, and accuracy goals. Capture baseline data volume, schedules, cache state, and workload profile. In read-only mode, deliver attribution, estimates, and the validation plan.

## Part 2 — Implementation and validation

1. Configure tags, ownership, dashboards, and alerts with available platform features. Verify billing lag and attribution coverage. Use budgets and hard limits consistent with provider guarantees and workload goals. If a limit can stop jobs, determine which workloads can be deferred and preserve capacity for critical ones.
2. Pilot an improvement such as reducing unnecessary reads, tuning materializations, or isolating backfill capacity. Reuse `incremental-analytics-transformations` for recurring rebuild costs and `lakehouse-table-maintenance` when file layout drives cost.
3. Compare before and after under equivalent conditions. Separate cached and uncached queries. Check results, bytes scanned or credits, runtime, tail latency, and freshness. Include storage and materialization maintenance costs. Test dashboards, recurring jobs, and backfills running together.
4. Verify savings on the bill once the window is reconciled. Record shifted costs, attribution limits, and rollback criteria. If spend falls but freshness misses its target, revise or roll back the change. Use `cloud-cost-optimization` for broader infrastructure expenses.

Deliver the attribution matrix, cost and performance baseline, controls implemented, comparison results, and pending billing checks.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If one dashboard query consumes half the budget, attribute it to the team and dashboard, reduce scans through partitioning and aggregation, and configure a per-team limit and alert.
