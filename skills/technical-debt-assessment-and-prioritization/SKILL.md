---
name: technical-debt-assessment-and-prioritization
description: "Use when identifying, measuring, and prioritizing technical debt in a codebase or system, and turning it into a justified repayment plan. Use para identificar, medir e priorizar dívida técnica em um código ou sistema e transformá-la em um plano de pagamento justificado."
---

# Technical debt assessment and prioritization

Decide which debt to repay, in what order, and why. See `../incremental-legacy-modernization/SKILL.md` for monolith modernization and service extraction, `../unused-code-and-data-cleanup/SKILL.md` for unused code and data, `../architecture-tradeoff-analysis/SKILL.md` for architecture alternatives, `../dependency-update-automation/SKILL.md` for dependency updates, and `../automated-regression-testing/SKILL.md` for testing.

## Part 1 — Review and diagnosis

1. Define scope and business context, including systems, near-term goals, and problems such as slow delivery, recurring bugs, risky changes, and incidents.
2. Gather evidence from version and incident history, test coverage, complexity, coupling, unsupported dependencies, slow builds, and missing documentation. Classify items by code, architecture, tests, infrastructure, dependencies, or process.
3. Distinguish deliberate tradeoffs with a repayment plan from accidental debt. Record when and why each item arose and the cost of deferring it.
4. Estimate the cost of carrying each item, the benefit of repayment, the effort and risk of addressing it, and dependencies between items. Document assumptions behind estimates of lost time, incidents, security risk, and delivery delays.
5. Prioritize return and risk. Give precedence to frequently changed areas, business blockers, and security or continuity risks over stable areas that rarely change.

In **read-only mode**, deliver the inventory and priorities as `Severity | Origin | Evidence | Applicability/Status | Recommended action` without changing code.

## Part 2 — Implementation and validation

1. Turn priority items into small tasks with verifiable outcomes and completion criteria, such as reducing build time, removing a problematic module, or testing a critical area.
2. Reserve visible capacity each cycle or link repayment to features that touch the area. Break large refactoring efforts into increments.
3. Protect current behavior with characterization tests before refactoring. Make small, reversible changes and verify equivalence, using `../differential-testing-and-migration-validation/SKILL.md` for migrations.
4. Measure effects on delivery time, defects, incidents, and builds, then update the plan. Assign an owner and review date to debt accepted deliberately.
5. Keep the list short and current. Remove items that are no longer relevant.

## Delivery

Deliver the evidence-backed inventory, priorities with costs and assumptions, repayment plan, completion criteria, tracking metrics, and decisions to accept debt.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If a payments module accounts for half of all bugs and few people feel comfortable changing it, characterize its behavior with tests, extract the most confusing part in small steps alongside upcoming features, and track whether incidents decline over the following months.

## Related skills

- [agile-planning-and-estimation](../agile-planning-and-estimation/SKILL.md) for including debt in the backlog and roadmap.
- [code-refactoring-and-safe-restructuring](../code-refactoring-and-safe-restructuring/SKILL.md) for safe refactoring.

In a partial installation, apply equivalent minimum checks and record open items.
