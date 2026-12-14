---
name: rabbitmq-implementation
description: Use when implementing RabbitMQ producers and consumers, configuring a broker, or improving the reliability and performance of an existing RabbitMQ integration. Use também para implementar ou otimizar produtores, consumidores, filas e confiabilidade no RabbitMQ.
---

# Efficient RabbitMQ implementation

Implement or optimize the integration using its delivery contract and representative load. Cover local Docker Compose and production requirements.

## 1. Map and define topology

- Detect the language, AMQP client, RabbitMQ version, deployment method, and existing topology. Identify producers, consumers, message size and volume, latency, durability, and ordering requirements. Preserve existing contracts or plan a compatible migration.
- Define exchanges, bindings, routing keys, queues, versioned schemas, and stable IDs. Match settings to the installed version. Consider quorum queues for durable queues requiring high availability. Size the cluster and verify behavior when quorum is lost.
- For local Docker Compose, configure the image version, health check, storage, and suitable credentials. In production, set up TLS, application identities, per-vhost permissions, restricted administration, limits, and monitoring. Preserve data when changing topology. For immutable properties, plan a new queue and controlled transfer.

## 2. Implement producers and consumers

- Reuse connections and manage channels according to the client rules. Use publisher confirms and bound in-flight publications. Where a publication must reach a queue, use `mandatory` and correlate returns with their publications. Verify confirmation and routing before reporting success.
- Use a transactional outbox or equivalent when a database write must emit an event. Treat delivery as uncertain after confirm timeout or connection loss. Reuse IDs on republish and make consumers tolerate duplicates.
- Acknowledge manually after persisting the effect and deduplication record in the same transaction when they share a database. For external effects, use an idempotency key supported by the destination or reconcile state before retrying. Restore channels, topology, and subscriptions after reconnect according to the client.
- Tune prefetch and concurrency for handler latency, dependency capacity, and ordering. Bound producer buffers and honor broker blocking signals. Use bounded retries with backoff for transient failures. Route permanent failures or exhausted retries to a DLQ and verify dead-letter policy and durability before relying on delivery.

## 3. Measure and operate

- Baseline publish and consume rates, confirmation and processing latency, ready and unacknowledged messages, redeliveries, DLQ, connections, and disk and memory alarms. Tune prefetch, concurrency, or the publish window with representative load and check regressions.
- Test unroutable messages, confirm timeouts, duplicates, crashes after persistence and before ACK, slow consumers, and invalid messages. In a suitable environment, verify broker recovery and the impact of losing a node in clustered deployments.
- Deliver code, configuration, and run instructions. Document guarantees at each stage, metrics and alerts, DLQ replay, and verified limits. Include outstanding production checks and rollback instructions when changing an existing integration.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Write an order and its outbox row in one transaction. Have the publisher wait for confirmation and check routing returns. On confirm timeout, keep the event pending and reuse its ID on retry. Have the consumer persist the effect with the ID before ACK. A redelivery after failure then finds the existing record and acknowledges it without repeating the effect.

### References

- [Publisher confirms and acknowledgments](https://www.rabbitmq.com/docs/confirms)
- [Reliability](https://www.rabbitmq.com/docs/reliability)
- [Quorum queues](https://www.rabbitmq.com/docs/quorum-queues)
