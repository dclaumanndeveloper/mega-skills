---
name: secure-redundant-apis
description: Use when building a secure highly available API or hardening an existing API across application replicas, databases, queues, and failover paths, or controlling retry budgets and cascading failures. Use também para implementar ou reforçar APIs seguras com redundância entre réplicas, banco, filas e failover, controlar retentativas e prevenir falhas em cascata.
---

# Secure and redundant APIs

Implement resilience without weakening security controls. Use [post-quantum-api-security](../post-quantum-api-security/SKILL.md) for authentication, authorization, transport security, key management and post-quantum assessment.

## 1. Define objectives and scope

- Detect the stack and map load balancer, replicas, database, queues, cache, identity, DNS, secrets and other critical dependencies. Identify where a single failure affects multiple replicas.
- Use the availability, recovery (RTO) and acceptable data loss (RPO) objectives to choose zones, regions and the replication strategy. Record assumptions when objectives are open. Define write blockers and which operations can degrade to read-only.
- Trace a request through clients, SDKs, the [gateway](../api-gateway-and-edge-routing/SKILL.md), [service mesh](../service-mesh-architecture/SKILL.md) and services. Record deadlines, implicit retries, circuit breakers and calls surviving cancellation per hop.
- Bound each path by multiplying total attempts per layer, including the initial attempt. Five layers with three attempts each can generate up to 243 calls to the destination if all repeat the entire downstream chain. Sum parallel paths and compare with traces and available capacity.

In **read-only mode**, deliver the call map and findings as `Severity | Origin | Evidence | Applicability/Status | Recommended action`. Stop without changing configuration or injecting faults. For full audits follow the reporting instructions in section 3.

## 2. Implement redundancy per layer

For new APIs, implement the main flow with the contract and the recovery mechanisms from the start. For existing APIs, preserve the contracts consumers use, introduce changes in stages and define rollback criteria.

| Layer | Implementation |
| --- | --- |
| API and load balancer | Run replicas in failure domains compatible with the objective. Keep necessary state in suitable shared storage. Separate readiness from liveness, take unavailable replicas out of rotation and let in-flight connections finish during an update. |
| Database | Use supported replication and failover. Isolate the old primary before accepting writes on the new one, per the platform's mechanism. Consider replication lag and the consistency required for critical reads. Keep backups and test restoration. |
| Queue | Configure redundancy and durability per the requirements. Acknowledge the message after persisting the result. Use stable identifiers and persistent deduplication in the consumer. Use a transactional outbox or an equivalent mechanism when a write and its publication must stay consistent. |
| Security dependencies | Verify identity, key and secret distribution, network policies and certificates on the primary and alternate routes. Keep authentication and authorization during degradation. If the access decision cannot be validated, refuse the protected operation. |

- Apply timeouts, concurrency limits and bounded retries for transient failures. For repeatable mutations, bind the idempotency key to the client or tenant, the operation and the request content. Persist the result and the local effect atomically when possible. If a timeout leaves the result of a commit or external effect indeterminate, reconcile the state before repeating.
- Where supported and required, configure the post-quantum profile per the reference skill. Confirm the negotiation on every hop and also on the failover path. If the profile is mandatory, refuse incompatible connections.

### Retry budgets and cascading failure prevention

1. Assign one retry owner per operation and disable overlapping retries. Set a per-request cap and an aggregate budget per dependency and window. For example, a 5% limit on 1,000 initial calls permits up to 50 extra attempts across all replicas. Share or partition the allowance without multiplying it on scale-out. Retries never earn new credits.
2. Propagate remaining deadlines and cancellation. Deduct queueing, connection time and response reserve. Stop waits and cancellable work on expiry. Preserve accepted durable work and reconcile uncertain effects.
3. For transient errors on operations safe to repeat, use capped exponential backoff with jitter. Honor valid Retry-After as a minimum delay. Stop if the delay and next attempt cannot fit the deadline or the budget is depleted.
4. Coordinate circuit breakers by dependency. Set minimum sample size, failure threshold, open duration and aggregate half-open probe cap. Do not retry open-circuit rejections. Restore traffic gradually after successful probes and reopen on renewed failure.

## 3. Verify and deliver

- Use isolated [resilience tests](../service-resilience-testing/SKILL.md) to simulate slow responses, simultaneous transient failures, cancellation and recovery across replicas. Compare attempts per initial call, p99 latency, saturation and work after cancellation against baseline. Verify the aggregate cap, absence of duplicate effects and recovery without a traffic spike. Deliver the limits matrix, measurements and rollback criteria.
- In a test environment, verify replica unavailability, primary switchover, replication lag and message redelivery per the architecture. Test a restart during a write, a repeated request and backup restoration when applicable. Measure recovery time and compare the observed data loss with the objective.
- Verify authorization, isolation between tenants, certificate validity and TLS negotiation during failover. Monitor errors, latency, saturation, replica lag and queue age without logging secrets.
- Deliver code, configuration and instructions to run, test and recover the service. Record evidence, measured objectives, gaps and environment dependencies. Run failure tests in a shared environment only with authorization for that target. In partial installations, if a referenced sibling skill is not installed locally, apply the equivalent minimal check and record what was left out of scope or pending instead of failing.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If the API loses the database's response while creating an order, check the idempotency key on the authorized primary before repeating the operation. If the transaction was committed, return the persisted result. Publish the event through the outbox and confirm processing in the consumer after persisting the result. Verify that the alternate route keeps the same access decisions.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
