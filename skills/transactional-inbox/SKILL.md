---
name: transactional-inbox
description: "Use when reviewing, implementing, or testing reliable receipt and transactional deduplication of Kafka messages, RabbitMQ deliveries, or incoming webhooks. Use também para revisar, implementar e testar o recebimento confiável e a deduplicação transacional de mensagens Kafka, entregas RabbitMQ ou webhooks recebidos."
---

# Reliable receipt with Transactional Inbox

Use the first part to assess and plan. Use the second when the request includes implementation.

## Part 1 — Reading and planning

- Map producers, consumers, webhooks, acknowledgment points, and persisted effects in read-only mode. Identify the transaction boundary and failure windows between delivery, persistence, and acknowledgment. Determine whether synchronous processing is required or durable receipt can be acknowledged before processing.
- Choose a stable identity scoped by sender, account or tenant, and logical consumer as needed. Confirm that the ID survives retries and replays. Define how to handle missing IDs or reuse with different content. Use a transport ID or offset only if its stability meets the contract.
- Set retention according to the longest expected retry, replay, and recovery window. Define the procedure when a deduplication record has expired. Document ordering, privacy, volume, states, and acceptance criteria.

## Part 2 — Implementation and testing

- Enforce uniqueness in storage under concurrency. Write the processing marker and local business changes in one transaction. Allow retry after rollback. When a delivery repeats a committed effect, respond according to the contract without reapplying it. Record materially different content under the same ID as a conflict and follow policy.
- For asynchronous processing, acknowledge only after persisting a durable receipt that can be resumed. Use recoverable states and leases. Write completion and the local effect in the same transaction. For emitted events use [transactional-outbox](../transactional-outbox/SKILL.md). For external effects use [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md) and reconcile uncertain outcomes before retrying.
- **Kafka:** Commit the next offset after persisting processing or durable receipt for all preceding messages in the partition. Handle rebalances and avoid advancing past pending work. See [kafka-stream-processing](../kafka-stream-processing/SKILL.md).
- **RabbitMQ:** Acknowledge manually after commit. Configure retries and failure routing according to policy while preserving event identity. See [rabbitmq-implementation](../rabbitmq-implementation/SKILL.md).
- **Webhooks:** Validate the signature, raw body, time window, and origin according to the provider contract before persistence. Return synchronous success after the local effect persists. When asynchronous processing is supported, return success after writing the durable receipt. Protect payloads and secrets.
- In an authorized environment, test concurrent duplicates, rollback, a crash after commit before acknowledgment, replay of old events, conflicting IDs, and recovery after failure. Check effect counts, offsets or ACKs, and HTTP responses. Deliver code, configuration, evidence, metrics, and the recovery procedure.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For an incoming payment event, write the provider ID and local order update in one transaction. If the response or ACK is lost, the next delivery finds the completed record and returns the appropriate acknowledgment without repeating the update.

In a partial installation, apply the equivalent minimum checks and record any pending work.
