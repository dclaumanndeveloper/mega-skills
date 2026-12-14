---
name: architecture-tests-and-module-boundaries
description: "Use when auditing or enforcing module boundaries in modular monoliths or multi-service monorepos. Use ao mapear dependências e automatizar testes de arquitetura no CI."
---

# Architecture tests and module boundaries

## Part 1 — Reading and planning

1. Read the architecture decisions, manifests, build configurations and entry points. Map modules, services, shared libraries and public interfaces. Identify the relevant direct and transitive dependencies.
2. Define the allowed dependencies, the direction between layers, which interfaces may be consumed and when cycles are forbidden. In monorepos, also map the contracts published between services and the generated-code dependencies.
3. Compare the rules with the current graph. Record each violation with its source, target and rule. Identify dynamic dependencies, runtime configuration and other relationships that static analysis may miss.
4. Deliver the dependency matrix, the findings and the adoption plan. For review requests, stop after the report.

## Part 2 — Implementation and testing

1. Reuse the stack's runner or analyzer, such as ArchUnit or dependency-cruiser. Resolve imports and aliases with the real build configuration. Cover the production sources and define separate rules for tests and generated code when necessary.
2. In modular monoliths, verify cycles, direction between layers and direct access to internal implementations. In monorepos with services, verify that each consumer uses public contracts or packages and that shared libraries respect the allowed dependencies.
3. When there are legacy violations, record a baseline per rule, source and target with a justification, owner and deadline. Configure the CI to identify new violations even when the total count stays the same. Remove resolved entries as the violations are fixed.
4. Test one allowed example and one forbidden example for each priority rule. Check that the analysis resolves aliases and detects cycles and indirect dependencies within the defined scope. Combine static analysis with integration tests or operational evidence for rules that depend on the runtime.
5. Run the checks locally and in CI when available. Deliver the configuration, the results, the recorded exceptions and the instructions to reproduce each failure.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

In a modular monolith, declare that the billing module may depend only on the orders public interface, write an architecture test that fails when internal classes are imported, record the current violations as a baseline and block only new ones in CI from then on.

## Related skills

- [incremental-legacy-modernization](../incremental-legacy-modernization/SKILL.md) to migrate modules and services gradually.
- [monorepo-build-and-ci](../monorepo-build-and-ci/SKILL.md) to map builds and dependencies in monorepos.
- [modular-monolith-design](../modular-monolith-design/SKILL.md) to design the modules whose boundaries these rules protect.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
