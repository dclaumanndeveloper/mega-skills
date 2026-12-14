---
name: database-sharding-architecture
description: "Use when selecting a database shard key, designing cross-shard routing, or rebalancing data across database instances. Use ao projetar sharding de bancos, escolher a chave de distribuição ou rebalancear shards."
---

# Database sharding architecture

## Part 1 — Review and diagnosis

1. Measure size, growth, throughput, peak latency, and saturation. Identify dominant access patterns, keys, and their distribution by volume and frequency. Confirm which limit requires sharding and assess options that retain a single database.
2. Compare key candidates by cardinality, stability, load concentration, query locality, and transaction boundaries. Compare range, hash, and directory distribution against access patterns. Verify whether the hottest unit can be subdivided without breaking invariants. Distinguish hot ranges from hot individual keys. Document uniqueness, queries without a shard key, ordering, and cross-shard transactions.
3. Define the authoritative map from logical partitions to physical instances, its revision, and write authority per partition. Set split and move criteria and bounds on lag, divergence, and traffic impact. Include temporary capacity, auxiliary copies, and residency restrictions. In read-only mode, deliver findings and a plan.

## Part 2 — Implementation and validation

1. Use native database routing when it meets the requirements. If routing is application-managed, centralize resolution. Check key placement at the destination before accepting operations. Define how stale maps are refreshed. Bound cross-shard query duration and concurrency and specify error and partial-result behavior.
2. Rehearse rebalancing in a test environment. Keep the source as the sole write authority during copy and synchronization. Reuse `database-migration` to validate parity at the same logical point and reconcile updates and deletes. Before transferring authority, fence stale writers at persistence, confirm changes are applied through the final checkpoint, and verify integrity. Serialize changes covering overlapping partitions to prevent concurrent transfers.
3. Validate the map revision in the write path, including for stale routers and workers. Retry only operations rejected before producing effects or with reconciled outcomes. If the destination accepted writes, pause and reconcile those changes before transferring authority back. If reconciliation cannot be verified, keep the destination authoritative or pause affected operations.
4. Test representative traffic, hot keys, cross-shard queries, stale maps, copy and cutover failures, and rollback after new writes. Compare load distribution and tail latency per shard. Verify that each operation had exactly one valid write destination, preserved invariants, and remains visible through authorized routes.

Deliver the shard key rationale, map and routing contract, rebalancing strategy, and test results. Use `distributed-transactions-and-sagas` when business operations require coordination across independent boundaries.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

When selecting a shard key for orders, avoid concentrating traffic on one shard, define routing and cross-shard queries, and test rebalancing with example data.

## Related skills

- [key-value-data-modeling](../key-value-data-modeling/SKILL.md) for key-value modeling.

In a partial installation, apply equivalent minimum checks and record pending items.
