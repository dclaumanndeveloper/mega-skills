---
name: key-value-data-modeling
description: "Use when designing or reviewing durable key-value data models from access patterns, including partition and sort keys, pagination, and conditional writes. Use também para modelar e validar bancos chave-valor persistentes com chaves de partição e ordenação, paginação e escritas condicionais."
---

# Durable key-value data modeling

Use this skill to design or review durable data primarily accessed by keys and ordered ranges. Gather business operations and invariants, cardinality, volume, workload distribution, and latency targets by operation.

## Review and planning

1. Identify the engine, version, and topology. Verify documented guarantees for durability, reads from tables and indexes, atomicity, transactions, ordering, and TTL. Record assumptions when the engine is undecided.
2. Build a matrix with operation, frequency, filters, ordering, access key, required consistency, and worst-case items or partitions read. Cover exact lookup, listing, and writes. Justify indexes and data copies and define how they stay consistent.
3. Propose key formats with examples, tenant isolation where applicable, stable tie-breaking for lists, and size limits. Check distribution under skewed traffic. If keys concentrate traffic, compare time-range and hash partitioning, including query cost, maximum partitions per read, and effects on invariants.
4. Define the atomic scope of each write and behavior under conflicts and retries. Specify how to recognize repeated requests, handle the same key with a different payload, and retrieve the outcome after a timeout. Use server time for expiry governed by a business rule. Treat asynchronous TTL deletion as cleanup.

In **read-only mode**, inspect accessible configuration, code, and metrics and deliver the matrix and validation plan. Record findings as `Severity | Source | Evidence | Applicability/Status | Recommended action`.

## Implementation and tests

1. Build an isolated pilot on the selected engine with synthetic data. Use native reads and writes conditional on existence or version. Preserve multi-item invariants within the supported atomic unit or revise the model.
2. Implement pagination with a query-bound cursor and a unique tie-breaker in the sort order. For multi-partition queries, track progress per partition and bound reads. Document how inserts and deletes between pages affect results. Use snapshots where required and supported.
3. Test write races, retries after timeouts, duplicate keys, index lag, page boundaries, and logical expiration before physical deletion. For a reservation, verify that two concurrent writes respect the available balance and that capture and expiration result in exactly one valid transition.
4. Load test with realistic skew and hot keys. Compare p95/p99 latency, conflicts, throttling, and read costs against targets. If a key is split, repeat consistency, pagination, and load tests.

## Deliverables and limits

Deliver the access matrix, key and index specifications, guarantees by operation, the pilot, and test evidence. Record pending measurements and conditions that would require redesign.

See `../document-database-modeling/SKILL.md` for document modeling and `../database-sharding-architecture/SKILL.md` for shard topology.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a customer orders table, use the customer as the partition key and the date plus identifier as the sort key. List recent orders with cursor pagination, use conditional writes to prevent duplicates, and check distribution with a customer who has millions of orders.

In a partial installation, use the engine documentation and limit the pilot to the key model.
