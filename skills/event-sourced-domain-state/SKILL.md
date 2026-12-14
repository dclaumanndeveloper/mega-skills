---
name: event-sourced-domain-state
description: "Use when domain write state must be reconstructed from an authoritative event stream (e.g. event sourcing, rebuild state from history, replay and evolve event schemas). Use ao projetar ou revisar Event Sourcing para o estado de domínio (p. ex.: event sourcing, reconstruir estado pelo histórico, reproduzir e evoluir eventos)."
---

# Event sourcing for domain state

## Part 1 — Reading and diagnosis

1. Identify which operations need to rebuild state or explain the sequence of decisions. Confirm whether the history will be the official source of the write state. Compare this option with current state plus an audit trail. Record operational cost, retention, privacy and recovery limits.
2. Define aggregate identity, consistency boundaries and the order of facts per flow. Model commands, events and invalid transitions. Specify the initial version, the concurrency semantics and the idempotency guarantees. Use `domain-driven-architecture` to clarify domain boundaries.
3. Inventory historical formats and data that must be protected. Document how to preserve the interpretation of old events and how to handle corrections and expiry of information. For adoption in an existing system, define the verifiable initial state and from when the history is complete. In read-only mode, deliver the diagnosis and the plan.

## Part 2 — Implementation and validation

1. Rebuild the aggregate with a deterministic function from the ordered events. Validate the command against that state. Write the resulting events atomically with the flow's expected version. On a conflict, reread the state and reevaluate the rule before any new attempt. Record the command identifier and its result together with the write, to recognize redeliveries without duplicating effects or events. Reject reuse of the key for a different intent.
2. Maintain the interpretation of old formats with compatible readers or deterministic conversion at read time. Record the version and the sequence per flow. On an unknown event or a sequence gap, stop the reconstruction and route the flow to diagnosis. If you use snapshots, validate that the state from the snapshot plus the following events matches a full read.
3. Separate applying events to state from publication and external effects. During reconstruction, keep effects disabled. Reuse `event-schema-evolution` for published contracts and `read-models-and-projections` for derived queries. When you need to publish with a delivery guarantee, validate the persistence boundary and use `transactional-outbox` where appropriate.
4. Test concurrent commands competing for the same invariant, the same command delivered twice, a version conflict and a timeout after the write. Rebuild from old histories, with and without a snapshot, and compare the state. Test recovery without external calls and verify that history failures stay visible. Use `event-replay-and-dlq-recovery` to reprocess messages in operation, when applicable.

Deliver the aggregate boundaries, the event catalog, the write contract, the reconstruction strategy and the test results.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For an account with a balance, write the deposit and withdrawal events as the source of truth, rebuild the balance from them and test replaying the history and evolving an event's format.
