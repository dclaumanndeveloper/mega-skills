---
name: transactional-outbox
description: "Use when reviewing or implementing reliable event publication with a transactional outbox, using a polling worker or change data capture with Kafka or RabbitMQ. Use também para revisar ou implementar a publicação confiável de eventos com outbox transacional, por worker de polling ou CDC com Kafka ou RabbitMQ."
---

# Reliable publication with the Transactional Outbox

Use the first part for reading and planning. Use the second when the request includes implementation and tests.

## Part 1 — Reading and planning

- Map the operations that write data and must emit events. Identify where the write is committed without a publication guarantee and where retries can create duplicate events. Locate the transactional boundary in the database and in the existing entry points.
- Identify the engine, version, broker, event contracts, consumers, volume, latency and the order required per entity. Compare a periodic-read worker with change data capture (CDC). Consider support, load on the database, log retention and recovery.
- Define a stable event identifier, type, version, entity key, minimal payload and destination. Document the required ordering, outbox retention, the expected broker acknowledgment and consumer idempotency. Deliver a plan with risks, success criteria and a transition strategy.

In **read-only mode**, deliver the publication points and the risks of loss or duplication in the format `Severity | Origin | Evidence | Applicability/State | Recommended action`, without changing the project.

## Part 2 — Implementation and testing

### Persist the event

- Write the business change and the outbox event in the same local transaction. Use the project's transactional mechanism and conventions. Confirm that rollback reverts both and that retries of the same intent preserve the event's logical identity.
- Preserve the identity, version and data needed for publication. Protect sensitive data and verify compatibility with [event-schema-evolution](../event-schema-evolution/SKILL.md). If migrating from an old publisher, plan the transition to avoid gaps and duplicate sends.

### Publish by worker or CDC

- **Worker:** fetch pending records in bounded batches. Coordinate concurrent reservation, allow resumption after the reservation expires and avoid holding transactions open during calls to the broker. Mark as published only after the required acknowledgment. On a transient error, use bounded retries with backoff. For an uncertain outcome, preserve the ID when trying again.
- **CDC:** capture outbox inserts using [change-data-capture](../change-data-capture/SKILL.md). Define the starting point and whether existing records should be published. Advance the checkpoint only after confirming the corresponding delivery to the destination. If the connector does not offer direct delivery to the chosen broker, use a bridge with a durable checkpoint and acknowledgment. Exclude outbox maintenance events, such as retention deletions, from the business flow.
- **Kafka:** publish with the defined partition key. Preserve per-entity order when required and use the client's acknowledgment guarantees according to [kafka-stream-processing](../kafka-stream-processing/SKILL.md).
- **RabbitMQ:** use publisher confirms and handle unroutable publications according to [rabbitmq-implementation](../rabbitmq-implementation/SKILL.md). A broker confirmation can accompany a message with no destination. Verify the routing before concluding delivery.
- Treat publication as at-least-once delivery when the flow can repeat after a failure. Ensure idempotent handling in the consumer according to [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md). Observe backlog, the age of the oldest event, failures and capture lag. Keep records until the defined recovery point.

### Verify and deliver

- In an authorized environment, test rollback, a crash after commit and before sending, a failure after acknowledgment and before marking or advancing the checkpoint, concurrency, no route and broker unavailability according to the path. Confirm eventual publication, uniqueness of effects, the necessary order and resumption. Use test data.
- Deliver migrations, code or configuration, metrics, the tests run and the recovery procedure. Record which paths and brokers were verified and the pending items per environment.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Write the order and the event in the same transaction. Simulate a crash right after the commit. After restarting the worker or connector, confirm that the order reaches the consumer. Simulate another crash before the local acknowledgment is recorded and verify that a possible redelivery preserves the identifier and does not duplicate the effect.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
