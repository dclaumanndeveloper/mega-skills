---
name: distributed-consistency-architecture
description: "Use when designing distributed consistency guarantees across replicas, services and caches, including read-your-writes, monotonic reads and causal ordering. Use para projetar consistência distribuída, leituras monotônicas, visibilidade após escrita e limites de defasagem."
---

# Distributed consistency

## Part 1 — Reading and diagnosis

1. Trace an acknowledged write to the user-visible read. Map the source of truth, replicas, caches, projections, regions, invalidation mechanisms and observable versions at each step.
2. Build a matrix per operation with scope (key, session or dataset), guarantee, tolerated staleness, latency budget and response when the guarantee fails. Distinguish reading your own writes, never going backwards in a session and observing causes before effects.
3. Choose linearizable reads for decisions requiring the latest committed value. For cross-record invariants check isolation and atomicity too. Use causal consistency for dependencies and eventual consistency when convergence suffices. Hard staleness bounds require evidence of freshness.

In **read-only mode**, deliver the assessment and findings as `Severity | Origin | Evidence | Applicability/Status | Recommended action`. Stop without changing systems or injecting faults.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

## Part 2 — Implementation and validation

1. Verify documented storage guarantees during failures and topology changes. In a fixed set of N replicas, R read responses and W write acknowledgments with R + W > N guarantee set intersection. This alone does not prove linearizability. Check version ordering and concurrent write resolution.
2. Propagate the acknowledged version within its authorized scope. For monotonic reads retain the latest observed version too. For cross-partition dependencies use the store's causal context. Never compare independent log positions as global numbers.
3. Serve cache or replica data only when it satisfies the requirement. Otherwise wait within the deadline, consult a sufficiently consistent source or explicitly return unavailable. Prevent delayed responses from overwriting newer versions.
4. In isolation delay replication, switch regions, reorder responses and simulate quorum loss. Capture start, finish, session and versions per operation. Verify sessions never regress, effects never precede dependencies and data converges after recovery.
5. Compare p99 latency, staleness, violations and source load before and after. Roll out per flow and revert routing to a path preserving the guarantee on any violation.

Deliver the guarantee matrix, read path diagram, changes, test histories and observed limitations.

### Example

To test read-your-writes and monotonic reads, update a profile to version 12. With a replica at version 10, verify the session receives at least version 12 or an explicit failure.

## Related skills

- [database-replication-and-failover](../database-replication-and-failover/SKILL.md) for replica configuration.
- [read-models-and-projections](../read-models-and-projections/SKILL.md) for event projections.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
