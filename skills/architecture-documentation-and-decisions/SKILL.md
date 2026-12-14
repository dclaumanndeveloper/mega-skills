---
name: architecture-documentation-and-decisions
description: "Use when documenting software architecture with C4 diagrams and architecture decision records. Use ao mapear a arquitetura e criar ou atualizar diagramas C4 e registros de decisões arquiteturais."
---

# Architecture documentation with C4 diagrams and ADRs

## Part 1 — Reading and planning

1. Read the entry points, manifests, deploy configurations, contracts and existing documentation. Identify systems, actors, applications, databases, queues, external integrations and owners.
2. Record evidence for elements and relationships. Separate what is implemented from what is proposed and note gaps when the deployed configuration or behavior cannot be verified.
3. Define the audience and the views needed. Prioritize the C4 model's context and containers and add components or deployment when the view answers a concrete question. Identify the decisions that explain the boundaries and contracts.
4. Deliver the inventory, the divergences and the update plan. For review requests, stop after the diagnosis.

## Part 2 — Implementation and validation

1. Create or update versionable diagrams in the format the project has adopted, such as Structurizr, Mermaid or PlantUML. Keep names consistent across views and identify responsibilities, relationship direction and protocols when known. In C4, treat containers as executable or deployable applications or data stores, according to the architecture.
2. Record each decision in an ADR with title, status, context, alternatives considered, decision, consequences and references. Mark proposals as proposed. For historical decisions without enough evidence, record the gap and leave the authorship or justification as unknown.
3. Link diagrams and ADRs to the relevant code, contracts and configurations. When superseding a decision, preserve the earlier record and add supersession links in both directions. Use an index, or keep the existing one, to ease navigation.
4. Render the diagrams and check names, boundaries, relationship direction and references. Compare the views that describe the current state with the project's sources. Keep future views separate and record limitations, unverified environments and gaps in integrations.
5. Deliver the diagram sources, the ADRs and the validation evidence. Document how to render and update the views along with relevant architecture changes.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a system with no documentation, produce a C4 context and container diagram from the code and manifests and record the decision to use a queue in an ADR, with context, alternatives and consequences.

## Related skills

- [architecture-tests-and-module-boundaries](../architecture-tests-and-module-boundaries/SKILL.md) to validate boundaries in CI.
- [incremental-legacy-modernization](../incremental-legacy-modernization/SKILL.md) to document modernization decisions and steps.
- [architecture-tradeoff-analysis](../architecture-tradeoff-analysis/SKILL.md) to compare alternatives before deciding.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
