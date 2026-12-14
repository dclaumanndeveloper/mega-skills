---
name: hexagonal-architecture
description: "Use when application rules are tightly coupled to frameworks, databases, queues, or external APIs, or when a use case needs ports and adapters (e.g. ports and adapters, business logic coupled to the framework or ORM, testable domain with fakes). Use ao aplicar ou revisar arquitetura hexagonal (p. ex.: portas e adaptadores, regra de negócio acoplada ao framework ou ORM, domínio testável com dublês)."
---

# Hexagonal architecture with ports and adapters

## Part 1 — Reading and diagnosis

1. Trace a use case from the real entry point, such as HTTP, a queue consumer or a CLI, to the external effects. Identify rules, dependencies, transactions and observable contracts. Examine validation, authentication and authorization, errors, repetition, observability and existing data.
2. Mark the infrastructure dependencies that cross the application boundary or make testing hard. Identify which need ports and which can stay as direct internal calls. Define the ports in terms of what the use case needs and record their guarantees, such as atomicity, ordering, indeterminate outcome, idempotency or eventual consistency when applicable.
3. Choose a representative flow and record the current behavior and the acceptance criteria. Delimit what is domain rule, application orchestration, transport translation and external integration. Use `domain-driven-architecture` if ownership of rules across modules needs to be clarified. In review mode, deliver the map, the findings and the proposed sequence.

## Part 2 — Implementation and validation

1. Move the orchestration into the use case and keep the invariants in the domain or the module that owns them. Keep the dependency direction pointing toward the core. The inbound adapter translates the message and the result to the external protocol. The outbound adapter implements the port and translates the vendor's types and failures. Do the wiring at the startup point the application already uses.
2. Connect the refactored flow to the real entry points. Preserve the public contract and the applicable guarantees of transaction, authorization and processing. When a use case combines local and remote effects, record where the state changes and how to recover interrupted operations. For effects that must survive a process failure, record the intent and the idempotency key before sending. On a remote timeout, treat the outcome as indeterminate until confirmed at the destination before repeating an operation that has an effect.
3. Test the use case with substitutes that preserve the ports' semantics, including relevant failures. Test the adapters with a representative test database, queue or service and check mapping, persistence, transaction and failure translation. Validate through the normal entry point at least one success scenario and one failure scenario, including repetition when applicable.
4. Use `architecture-tests-and-module-boundaries` to protect the dependency rules that matter for the flow. Widen the refactoring only after validating the first flow, recording remaining dependencies and the adoption steps.

Deliver the dependency map, the flow's ports and adapters, the impact on contracts and the test results. Identify checks that depend on unavailable infrastructure.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If a business rule calls the ORM and an external API directly, define ports for those accesses, move the rule into an independent use case and test it with fake adapters.
