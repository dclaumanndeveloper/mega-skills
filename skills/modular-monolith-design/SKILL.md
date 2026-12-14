---
name: modular-monolith-design
description: "Use when designing a modular monolith or untangling in-process module dependencies, shared data access, and transaction boundaries (e.g. split into modules with clear boundaries, modules reading each other's tables). Use ao criar ou reorganizar um monólito modular (p. ex.: dividir em módulos com fronteiras claras, módulos que leem as tabelas uns dos outros)."
---

# Modular monolith architecture

## Part 1 — Reading and diagnosis

1. Confirm the deployment unit, the runtime processes and the module boundaries. Map a real flow from the entry point to the database, including imports, runtime calls, events and asynchronous tasks. Identify cyclic dependencies, shared components, direct table access and transactions that cross modules.
2. Define the owner of each rule and of the data that supports it. Distinguish interfaces for domain operations from reads for reports and queries. Record the invariants that require atomicity and the cases where stale data would be acceptable. Use `domain-driven-architecture` when the business boundaries are still under discussion.
3. Propose a dependency graph and a public interface for each affected module. Choose a representative flow, define the contracts to preserve and list the legacy accesses that still need to be migrated. In read-only mode, deliver the diagnosis and the proposed sequence without changing code, data or configuration.

## Part 2 — Implementation and validation

1. Expose the module's operations through internal contracts and encapsulate implementations and writes. To break cycles, put the flow's coordination at a point that can call the modules without creating reciprocal dependencies. Keep in-process dependencies compatible with joint deployment and preserve observable semantics.
2. Migrate one flow through the existing entry point. If the rule requires atomic writes across distinct modules, coordinate the transaction in the use case and make the operations join the same local transaction. When adopting events or projections, make explicit what happens after the commit and how to handle failures and repetition. A shared database can serve several modules, with writes under the responsibility of the respective owner.
3. For queries and reports across modules, preserve the freshness guarantees and the read contracts. Use an explicit read query or a projection where it makes sense and record the schema dependencies. If legacy direct accesses remain, document owners and criteria for removing them.
4. Test the modules' rules and contracts and repeat the flow through the real entry point with database integration. Simulate a partial failure and verify the rollback of the writes that must be atomic. Test concurrency and reprocessing when applicable. Compare the reports' results before and after. Use `architecture-tests-and-module-boundaries` to detect cycles and forbidden dependencies and adopt the controls in stages to prevent new violations.
5. Record the first migrated flow, the dependencies that still exist and the compatibility checks. Use `incremental-legacy-modernization` to plan later changes.

Deliver the map of modules and data, the flow's contracts, the transaction strategy and the test results.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If modules access each other's tables, define a public interface per module, move data access inside each one and verify the boundaries with an architecture test.

## Related skills

- [domain-driven-architecture](../domain-driven-architecture/SKILL.md) to model the domain by contexts.
- [hexagonal-architecture](../hexagonal-architecture/SKILL.md) to isolate the domain with ports and adapters.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
