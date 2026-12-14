---
name: read-models-and-projections
description: "Use when evaluating, implementing, or testing event-driven read models, materialized projections, and rebuilds (e.g. CQRS read model, denormalized view built from events, projection lagging or stale, rebuild a projection). Use também para avaliar, implementar ou testar modelos de leitura, projeções materializadas e reconstruções (p. ex.: modelo de leitura CQRS, visão materializada a partir de eventos, projeção atrasada, reconstruir projeção)."
---

# Read models and projections

Design the read model from a real query. Keep the source of truth identifiable and verify the projection's lag, consistency and recovery.

**Execution mode:** for review or audit requests, stay in read-only mode (no file edits, CI changes, deployments or environment changes) and deliver only a diagnosis and a prioritized plan. Move to implementation mode only when the request explicitly authorizes changes.

## 1. Assess and design

- Identify queries, consumers, filters, sorting, permissions, volume and the latency and freshness targets. Measure the baseline. Document which data needs immediate consistency and which can tolerate lag.
- Compare direct queries, materialized views and event-based projections according to the stack. Choose the smallest solution that meets the targets and record storage, update and operating costs.
- Define the source of truth, schema, keys, indexes, version, and the access and transformation rules, including deletions. For events, confirm the contract, the available history, partitioning, ordering and update semantics.

## 2. Implement the update

- Reuse the existing pipeline. Preserve stable event identity and deduplicate effects. Handle late events with versioning or ordering suited to the entity. When gaps prevent applying deltas, wait or reconcile with the source.
- Persist progress together with the effect when possible. Acknowledge the event after writing the projection and allow safe redelivery. If the source offers independent positions per partition, keep the corresponding checkpoints and advance only through the processed prefix.
- Monitor data age, lag, errors and divergences. Isolate accounts and apply authorization on reads. Consult [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md) and [event-replay-and-dlq-recovery](../event-replay-and-dlq-recovery/SKILL.md) as needed.

## 3. Rebuild and test

- Build the new projection in a separate target. Tie a consistent snapshot to the corresponding checkpoint or replay the available history when it is complete. Keep applying changes until the defined point is reached. Confirm the retention needed and prevent external effects during the rebuild.
- Validate source and projection at the same logical point with counts, samples, invariants and representative queries. Test insertion and deletion, duplicates, delays, failure before and after the checkpoint, resumption and rebuilding with concurrent writes.
- Before switching the read target, confirm compatibility, parity, acceptable lag and authorization. Keep the previous projection during the agreed window. Plan how to keep it updated or sync it before a rollback.
- Deliver the design, implementation, tests, metrics, limits and the rebuild and switch procedures, reporting findings and divergences in the minimal schema `Severity | Origin | Evidence | Applicability/State | Recommended action`. Record which steps were rehearsed and which took place in the target environment. In partial installations, if a referenced sibling skill is not installed locally, apply the equivalent minimal check and record what was left out of scope or pending instead of failing.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

An orders view aggregates payment, stock and shipping. Test redeliveries and make sure an old status does not overwrite a new one. Rebuild another version of the view, follow the changes during the process and compare with the source before switching the query.

## Related skills

- [event-sourced-domain-state](../event-sourced-domain-state/SKILL.md) to derive domain state from events.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
