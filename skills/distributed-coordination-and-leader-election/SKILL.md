---
name: distributed-coordination-and-leader-election
description: "Use when designing or auditing distributed locks, leader election, leases and fencing tokens to prevent stale writes after failover. Use para projetar ou revisar coordenação distribuída, eleição de líder, locks distribuídos e bloqueio de escritas de líderes antigos."
---

# Distributed coordination and leader election

## Part 1 — Reading and diagnosis

1. Identify the protected resource, competing replicas and effect requiring exclusivity. Define leadership scope (global, tenant or partition), tolerable leaderless time and safe behavior without quorum.
2. Compare a transactional constraint at the destination, a partitioned queue and a lease from a consensus-backed coordinator. Prefer the simplest mechanism that preserves the invariant during failures.
3. Trace acquisition, renewal, release and every write path. Check process pauses, network delays and coordinator restores. Lease expiry cannot stop an isolated leader or cancel in-flight requests.

In **read-only mode**, deliver the assessment and findings as `Severity | Origin | Evidence | Applicability/Status | Recommended action`. Stop without changing systems or injecting faults.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

## Part 2 — Implementation and validation

1. Use the coordinator's documented election or lock primitive. Assign a unique process incarnation and a strictly increasing generation per successful acquisition. Condition renewal and release on holder and generation. Leave renewal margin for measured delays.
2. When confirmation is missing by the safety deadline, stop new work and cancel pending tasks where possible. Prevent elections without quorum. After recovery, compete again with bounded jitter.
3. Before activating a new leader, register its generation at the protected destination. Atomically check each write's fencing token against the active generation with the mutation. Prevent regression after restore. If the destination cannot check tokens, use a trusted transactional barrier or document the missing guarantee.
4. Deduplicate repeated effects within a generation by operation ID. Record leadership transitions, renewal failures, leaderless time and rejected writes.
5. In a lab, pause the leader beyond expiry, elect another, confirm its generation and resume the old one. Verify delayed writes and release by the former holder are rejected. Simulate partition, quorum loss and restart. Confirm automatic recovery without conflicting effects.

Deliver the state diagram, coordination decision, changes, operation history and measured recovery time. To roll back, pause writers and preserve the highest generation before enabling a single compatible version.

### Example

Test leader election with distributed locks in a replicated scheduler. After generation 42 takes over the partition, resume generation 41 and verify the destination rejects stale writes using fencing tokens.

## Related skills

- [concurrency-and-race-condition-diagnosis](../concurrency-and-race-condition-diagnosis/SKILL.md) for local races.
- [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md) for repeated effects.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
