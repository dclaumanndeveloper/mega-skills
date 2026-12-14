---
name: post-quantum-microservices
description: Use when extracting microservices from an existing codebase or building new microservices with secure, post-quantum-capable service-to-service communication. Use também para extrair ou criar microserviços com comunicação segura e suporte pós-quântico.
---

# Microservices with post-quantum communication

Implement a runnable service and its integrations. Use [post-quantum-api-security](../post-quantum-api-security/SKILL.md) for API controls, cryptographic standards, and key management.

## Define boundaries and contracts

- Identify the existing stack, infrastructure, and conventions. Define services by business capability and data ownership. Identify consumers, dependencies, transactions, latency requirements, and consistency requirements.
- Use synchronous calls when consumers need an immediate answer and events when reactions can be asynchronous. Define versioned schemas, identity, authorization, errors, timeouts, and consumer compatibility.
- For durable messages, account for redelivery and ordering according to the contract. Make consumers idempotent. Use a transactional outbox or equivalent when a write and publication must remain consistent.

## Implement in new or existing code

| Starting point | Workflow |
| --- | --- |
| New code | Implement a complete business capability with configuration, service-owned storage, contracts, and integration tests. Reuse compatible project infrastructure. |
| Existing code | Map consumers, database access, and current behavior. Extract one capability at a time. Preserve contracts with a compatibility layer when needed and shift traffic gradually. |

- If a database is shared during transition, identify the source of truth and sole writer for each dataset. Plan initial copying, change synchronization, parity checks, and transfer of write authority. Account for post-cutover writes when designing rollback.
- Define timeouts, bounded retries, and failure monitoring. Propagate correlation IDs across calls and events. Keep payloads, credentials, and keys confidential in logs.

## Protect service-to-service communication

- Inventory HTTP and gRPC connections, proxy and service mesh hops, and broker producer, consumer, and replication connections. Record peers, TLS termination, installed versions, and protection requirements per hop.
- Use service identities, authorization per call or topic, and TLS certificate verification. When both peers support a standardized hybrid profile with ML-KEM and policy allows it, configure it and confirm the negotiated group. Document peer authentication separately. For a mesh, verify the exact hop the proxies protect.
- For durable events, assess payload and key protection against broker retention and access. If end-to-end protection beyond TLS is needed, use a published protocol supported by producers and consumers.
- If a component lacks the required profile, identify the hop and prepare an upgrade or replacement. Where policy allows a transition, retain authenticated TLS and document exception scope, telemetry, expiration, and exit criteria. Fail connections on mandatory hops when the required profile cannot be negotiated.

## Validate and deliver

- Run contract and integration tests for synchronous calls and repeat delivery where events are used. For extractions, verify parity, consistency under partial failure, and cutover and rollback feasibility. Use representative dependencies when available.
- Verify the negotiated profile per hop in a test environment. Test incompatible peers, credential rotation, and latency impact. Record measured hops and dependencies on target infrastructure.
- Deliver runnable code, contracts, and configuration. Summarize data ownership, integrations, post-quantum coverage, and pending work. Include migration and rollback order for extractions.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

When extracting orders, keep a single writer during initial copy and synchronization. Verify parity before transferring authority and routing traffic. Use an outbox to publish changes and handle repeat deliveries in consumers. If the broker lacks the hybrid profile, document producer and consumer gaps separately and validate the upgrade before requiring the profile on those hops.

In a partial installation, apply equivalent minimum checks and record pending items.
