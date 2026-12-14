---
name: spec-to-implementation
description: "Use when turning a specification into an implementation for a new or existing feature. Use ao transformar requisitos de funcionalidades novas ou existentes em alterações verificáveis."
---

# From specification to implementation

## Part 1 — Review and planning

1. Read the specification, issue, or conversation that defines the goal. Review relevant instructions, code, and tests. Identify requirements, acceptance criteria, dependencies, and open decisions.
2. For new features, map entry points, contracts, and data. For changes to existing features, review current flows, dependent callers, and legacy data. Record which behavior must change and which behavior callers still rely on.
3. Distinguish explicit requirements from assumptions. Resolve reversible choices using project conventions and record the decision. Clarify choices that materially change scope or expected behavior.
4. Break work into verifiable steps. Map each requirement to the expected change, dependencies, and planned checks. For planning-only requests, deliver the plan and open decisions.

## Part 2 — Implementation and validation

1. Work through the project's normal interface and reuse existing components, contracts, and infrastructure where appropriate. Validate one complete flow first for new features. For changes, check effects on callers and existing records.
2. Work in dependency order. Run relevant checks after each change and keep requirements, changes, and evidence linked. Record decisions about divergences before changing scope.
3. Verify acceptance criteria against the final state. Cover success and failure cases that affect requirements. Check relevant consistency and compatibility for migrations, retries, and concurrent versions.
4. Deliver changes, evidence by requirement, decisions, and pending checks. Record the commit, environment, or artifact used for validation when relevant.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Given a specification for an order filter, extract verifiable requirements, implement them in small steps with tests for each criterion, and confirm the final implementation meets them all.

## Reference and related skills

- [OpenAI Skills — Notion Spec to Implementation](https://github.com/openai/skills/tree/main/skills/.curated/notion-spec-to-implementation) for turning specifications into tasks. This skill accepts different sources and adds compatibility checks for changes.
- [delivery-verification](../delivery-verification/SKILL.md) for checking final delivery evidence.
- [requirements-discovery-and-solution-design](../requirements-discovery-and-solution-design/SKILL.md) for discovering requirements before writing the specification.

In a partial installation, apply equivalent minimum checks and record open items.
