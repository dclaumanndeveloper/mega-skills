---
name: domain-driven-architecture
description: "Use when a software system needs domain boundaries, bounded contexts, clear ownership of business rules, or a gradual modularization plan. Use ao definir limites de domínio ou reorganizar regras de negócio entre módulos."
---

# Domain-driven architecture

## Part 1 — Reading and diagnosis

1. Walk through representative flows with the people who know the business. Record terms, decisions, rules, exceptions and states. When the same term has different meanings, document each meaning in the context where it is used.
2. Map the flow in the existing code, tables, events and APIs. Identify who writes each piece of data, which consumers read it directly and where rules are repeated. Distinguish duplication of one business decision from different policies that merely look alike. In review mode, deliver the findings and the map without changing code or data.
3. Propose bounded contexts and make their relationships, responsibilities and contracts explicit. Identify the invariants that must be guaranteed in a single transaction and the flows that can tolerate eventual consistency. Choose module boundaries based on the business and assess the deployment topology separately.
4. Choose a small, representative flow to validate the boundaries. Record the alternatives, the contracts to preserve and the acceptance criteria. Use `architecture-documentation-and-decisions` to consolidate the decision and the map.

## Part 2 — Implementation and validation

1. Define the context's public interface and the types exchanged. Keep the invariants in the owning module and translate concepts when they cross boundaries. If a legacy area still depends on a shared table or model, inventory the accesses and migrate the consumers gradually through a compatible interface.
2. Implement the chosen flow using the existing entry points. Record who may write each piece of state during the transition and avoid concurrent writes through different paths. In a distributed flow, document how to handle failures, repetition and compensation when applicable. Use `distributed-transactions-and-sagas` if the flow must coordinate independent transactions.
3. Validate the rules with business examples, including exceptions, invalid transitions and, when applicable, repetition, concurrency and partial failures. Test the contracts for existing and new consumers. Verify the direction of dependencies and data access according to the policy defined with `architecture-tests-and-module-boundaries`. For production changes, rehearse turning off the new route and check compatibility with data already written. Use `incremental-legacy-modernization` to plan the next steps.
4. Compare the flow's behavior with the baseline without duplicating writes or external effects, and record validated boundaries, remaining dependencies and pending decisions. If the evidence invalidates a proposed boundary, adjust the map before widening adoption.

Deliver the glossary per context, the map of contexts and data, the contracts of the implemented flow and the test results.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

In a store where "customer" means different things in sales and in support, separate the two contexts, define who owns each piece of data, connect them through an event with a contract and extract first the context with the fewest dependencies, keeping the rest in the monolith.

## Related skills

- [business-decision-table-design](../business-decision-table-design/SKILL.md) to model decision rules in tables.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
