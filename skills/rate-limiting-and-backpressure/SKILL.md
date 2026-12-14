---
name: rate-limiting-and-backpressure
description: Use when designing, implementing, or testing HTTP rate limits, overload protection, and backpressure for queues and workers. Use também para auditar ou implementar rate limiting, proteção contra sobrecarga e backpressure em APIs e filas.
---

# Traffic limits and overload protection

Control the admission of work to keep critical flows within measured capacity. Preserve contracts, per-client isolation and processing integrity.

**Execution mode:** for review or audit requests, stay in read-only mode (no editing files, changing CI, deploying or making environment changes) and deliver only a diagnosis and a prioritized plan. Move to implementation mode only when the request explicitly authorizes changes.

## 1. Measure and define policies

- Identify entry points, authenticated identity, cost per operation, sustained capacity and dependency limits. Use [load-and-capacity-testing](../load-and-capacity-testing/SKILL.md) and consider the reaction time of [autoscaling](../autoscaling-and-capacity-management/SKILL.md).
- Define limits per client, operation and service where relevant. Record rate, burst, concurrency and the behavior on reaching the limit. Reserve capacity for critical flows if the project requires it. Define a ceiling on waiting or queueing to prevent unbounded growth.

## 2. Protect HTTP APIs

- Reuse the project's gateway or middleware. Use a trusted identity and normalize counting keys. Confirm which limits are local and which must hold across replicas. For shared limits, verify atomicity, expiry and behavior when the store is unavailable.
- Emit 429 when the requester exceeds its quota and 503 when the service is temporarily unavailable from general overload, per the contract. Use Retry-After when there is a suitable estimate. Limit retries with progressive backoff and jitter in controlled clients. Preserve idempotency for write operations.

## 3. Control queues and workers

- Limit in-flight publishes, buffers, prefetch and consumption concurrency by the capacity of the dependencies. Consider pools, replicas in transition and tasks that need ordering. Reuse [rabbitmq-implementation](../rabbitmq-implementation/SKILL.md) when applicable.
- Define the behavior when the queue or dependency nears the limit. Reduce admission, slow the producer or refuse work per the contract. Preserve the agreed guarantees for tasks already accepted. Use bounded retries and avoid immediate re-routing in a loop.
- When scaling down or stopping workers, drain tasks and acknowledge the message after persisting the result. Verify redelivery and deduplication when processing is interrupted.

## 4. Test and deliver

- In an authorized environment, test representative load, a burst from one client, multiple replicas, limiter recovery, a slow consumer and dependency saturation. Confirm that other clients keep the defined objectives and that the backlog returns to normal levels.
- Measure latency per flow, rejections by reason, queue age, completed throughput and load on the origin. Deliver the policy, configuration, tests, before-and-after comparison, rollback conditions and open items, reporting findings in the minimal schema `Severity | Origin | Evidence | Applicability/State | Recommended action`. Enable production controls within the authorized scope. In partial installations, if a referenced sibling skill is not installed locally, apply the equivalent minimal check and record what was left out of scope or pending instead of failing.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Apply a per-account limit on an API that creates orders and separately limit the workers' concurrent work. During a burst from a test account, verify 429 for that account, success for the others and stable database connections.

## Related skills

- [business-flow-abuse-prevention](../business-flow-abuse-prevention/SKILL.md) to prevent abuse of business flows.
- [ddos-waf-and-bot-protection](../ddos-waf-and-bot-protection/SKILL.md) for edge defense against attacks and bots.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
