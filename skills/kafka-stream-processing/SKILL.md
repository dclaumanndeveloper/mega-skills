---
name: kafka-stream-processing
description: "Use when reviewing, planning, implementing, or testing conventional Kafka consumers or Kafka Streams topologies with windows and aggregations. Use também para revisar, planejar, implementar e testar consumidores Kafka convencionais ou topologias Kafka Streams com janelas e agregações."
---

# Kafka and real-time stream processing

Use the first part to review and plan. Use the second when the request includes project changes.

## Part 1 — Reading and planning

- Inspect configuration and code in read-only mode. Identify Kafka and client versions, topics, partitions, keys, groups, retention, compaction, and event contracts. Map effects written to Kafka and effects that depend on databases or APIs.
- Record per-key ordering, acceptable lag, recovery, and replay requirements. Measure lag per partition, event age, key distribution, and processing duration when telemetry is available. Assess how adding partitions affects per-key ordering.
- Choose a conventional consumer for simple effects or Kafka Streams for transformations, joins, and stateful aggregations. Define event time, window length, grace period, and late-event behavior. Deliver the plan, guarantees, risks, acceptance criteria, and gaps.

In **read-only mode**, report topics, producers, consumers, and delivery risks using `Severity | Source | Evidence | Applicability/Status | Recommended action`. Leave the project untouched.

## Part 2 — Implementation and testing

### Conventional consumers

- Configure producers for the project's delivery guarantees. Use stable keys to keep related events in one partition. Preserve IDs across retries and verify compatibility with [event-schema-evolution](../event-schema-evolution/SKILL.md).
- Commit the next offset only after all effects through the last contiguous completed position in the partition are persisted. When a rebalance revokes a partition, stop work for it and account for effects already started. Keep deduplication or idempotency at external destinations. Use [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md) for uncertain outcomes.
- Bound concurrency, pause consumption as needed, and limit retries to match downstream capacity. Verify ordering before routing records to retry or failure queues. Configure recovery with [event-replay-and-dlq-recovery](../event-replay-and-dlq-recovery/SKILL.md) where applicable.

### Kafka Streams

- Version the topology and preserve the application ID for compatible upgrades. Define serdes, partitioning, repartitioning, state stores, and changelogs. Plan state compatibility and a parallel rebuild if needed before changing state.
- Use event timestamps according to the contract and configure windows, grace periods, and state retention. Document whether the destination receives intermediate or final results and how records arriving after a window closes are handled.
- Use `exactly_once_v2` when supported and required for processing across Kafka topics and Streams-managed state. Implement separate guarantees for effects in databases or APIs.

### Verify and deliver

- In an authorized environment, test publishing, consumption, restart, rebalance, duplicates, and failure between an effect and the offset commit. For Streams, test window boundaries, out-of-order and late records, and state restoration. Use deterministic topology tests and a test broker for integration and recovery.
- Deliver configuration, code, evidence of lag and consistency, the recovery procedure, and outstanding checks. Follow environment authorization when changing shared topics, offsets, or applications.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To update an order index, key events by order and reject updates older than the indexed version. To count orders per minute, use event-time windows, test late arrivals, and verify state restoration after restarting the application.

In a partial installation, apply the equivalent minimum checks and record any pending work.
