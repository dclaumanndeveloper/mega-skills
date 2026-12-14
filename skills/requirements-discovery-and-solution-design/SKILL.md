---
name: requirements-discovery-and-solution-design
description: "Use when clarifying requirements, comparing designs for a new feature, or redesigning an existing workflow. Use ao descobrir requisitos e desenhar ou validar soluções."
---

# Requirements discovery and solution design

## Part 1 — Review and diagnosis

1. Read the request, code, and relevant documentation. Identify the people using the workflow, the outcome they need, and applicable technical, operational, and business constraints.
2. For new features, describe the expected journey and integrations. For redesigns, map the current flow, its consumers, existing data, and friction points. Record evidence and behaviors that must be preserved.
3. Distinguish confirmed requirements, assumptions, and open decisions. Clarify questions that change scope or the expected outcome. For diagnostic requests, deliver the problem map and open decisions.

## Part 2 — Design and validation

1. Compare viable approaches when a meaningful choice exists. Evaluate effort, user experience, operating costs, and reversibility. For redesigns, assess compatibility, migration, and coexistence of versions.
2. Record the chosen option and its rationale. Describe the journey, contracts, states, and relevant failures. Define observable acceptance criteria for primary flows, exceptions, and compatibility.
3. When uncertainty requires practical validation, build a prototype within the authorized scope. Define the question and expected result before testing. Record what the prototype demonstrated and what remains open.
4. Deliver a short specification covering scope, decisions, acceptance criteria, and dependencies. Use it as input for implementation when that phase is part of the request.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Before building an approval workflow, interview its users, capture requirements and constraints, compare two options and their risks, and validate the chosen option with a prototype or usage scenario.

## Reference and related skills

- [Superpowers — Brainstorming](https://github.com/obra/superpowers/tree/main/skills/brainstorming) for exploring needs and comparing approaches.
- [spec-to-implementation](../spec-to-implementation/SKILL.md) for converting the specification into verifiable steps.
- [architecture-documentation-and-decisions](../architecture-documentation-and-decisions/SKILL.md) for durable architecture decision records.
- [usability-testing-and-ux-research](../usability-testing-and-ux-research/SKILL.md) for validating with real users.
- [agile-planning-and-estimation](../agile-planning-and-estimation/SKILL.md) for planning and prioritizing delivery after defining what to build.

In a partial installation, apply equivalent minimum checks and record open items.
