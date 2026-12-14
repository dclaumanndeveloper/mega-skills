---
name: domain-state-machine-design
description: "Use when a business entity needs explicit lifecycle states, guarded transitions, or consistent handling of concurrent commands. Use ao modelar ou revisar máquinas de estados para fluxos de negócio."
---

# State machines for business workflows

## Part 1 — Review and diagnosis

1. Pick an entity and map state writers across entry points such as APIs, scheduled jobs, and external events. Identify implicit states, conflicting flags, and duplicated rules. Distinguish lifecycle stages from attributes that can change independently.
2. Build a table with source state, command or event, guards, actor, target state, and observable outcome. Include initial and terminal states, deadlines, forbidden transitions, and behavior for repeated commands, late events, and concurrency. Document invariants with business examples.
3. Inventory persisted states and existing consumers. Define how to recognize legacy records and handle unmapped states. In read-only mode, deliver the table, findings, and plan without modifying code or data.

## Part 2 — Implementation and validation

1. Centralize transition decisions in the responsible module and reuse them across existing entry points. Apply authorization and evaluate guards against current state. Persist transitions atomically using transactions or conditional writes appropriate to storage. On conflict, reread and reevaluate guards. Preserve responses that existing consumers rely on.
2. Distinguish duplicate commands, concurrent conflicts, and new external facts. Retain deduplication identifiers and preserve terminal states when delayed events arrive. For example, payment confirmation after cancellation should follow reconciliation or refund policy and should not automatically reopen the order. Use `transactional-outbox` for effects published after commit and `distributed-transactions-and-sagas` for cross-service compensation.
3. Apply the model to a pilot flow. Test valid and invalid transitions, concurrency, redelivery, expiration, late events, and legacy reads through the actual entry point. Verify that rejected transitions have no side effects and that publication failures keep intended and confirmed effects distinguishable.
4. Record the table and evidence alongside the code. Use `domain-driven-architecture` to establish responsibility across modules and `event-sourced-domain-state` when event history is authoritative.

Deliver the state table or diagram, invariants, pilot workflow or plan, test results, and pending compatibility checks.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For orders, list states such as created, paid, shipped, delivered, and canceled. Define transitions with guards and actors, make a second payment command idempotent, disallow cancellation after delivery, and use a conditional update to protect against concurrent commands.
