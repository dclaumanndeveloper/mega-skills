---
name: agile-planning-and-estimation
description: "Use when planning iterative software delivery: shaping and prioritizing a backlog, slicing work, estimating, forecasting delivery, and maintaining a roadmap. Use para planejar a entrega iterativa de software: organizar e priorizar o backlog, fatiar o trabalho, estimar, prever entregas e manter um roadmap."
---

# Agile planning, estimation, and roadmaps

Plan and track a team's work. See [requirements-discovery-and-solution-design](../requirements-discovery-and-solution-design/SKILL.md) for requirements and design, [spec-to-implementation](../spec-to-implementation/SKILL.md) for turning specifications into code, [technical-debt-assessment-and-prioritization](../technical-debt-assessment-and-prioritization/SKILL.md) for technical debt, and [release-readiness-review](../release-readiness-review/SKILL.md) for release readiness.

## Part 1 — Review and diagnosis

1. Review the backlog, board, completion history, commitments, capacity, external dependencies, and tracking process. Identify oversized, vague, duplicate, or unowned items.
2. Check that each item has an expected user or business outcome, verifiable acceptance criteria, a size that fits in a few days, and known dependencies. Require acceptance criteria before scheduling an item for an iteration.
3. Measure observed throughput, cycle time, and work in progress. Use observed variation to estimate date ranges.
4. Review prioritization criteria such as value, urgency, risk, and cost of delay. Identify decision owners and stalled items. Distinguish firm commitments from intentions.

In **read-only mode**, deliver findings as `Severity | Origin | Evidence | Applicability/Status | Recommended action` without changing the project.

## Part 2 — Implementation and validation

1. Slice work into small, demonstrable deliveries across the necessary layers. Each slice should have an acceptance criterion and fit within a few days.
2. Choose estimation methods that match the context. Use relative sizes or item counts when items are comparable. Check against historical results, state assumptions, and express uncertainty in ranges.
3. Forecast from observed throughput, for example by simulating weekly completion counts. State probabilities such as an 85% chance by week 12. Update the forecast each iteration.
4. Maintain a roadmap by outcome and horizon, such as now, next, and later. Record changes and reasons, and flag dependencies and risks that affect timing.
5. Set work-in-progress limits and a refinement cadence. Define what can enter mid-iteration and what it displaces.
6. Check that upcoming items are ready, capacity covers commitments, and dependencies are resolved.

## Delivery

Deliver a refined backlog with acceptance criteria, prioritization rationale, forecast ranges and assumptions, a horizon-based roadmap, and open decisions and risks with owners.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a team that regularly misses deadlines, measure cycle time over the last 12 weeks, split the epic into vertical slices of up to three days, forecast delivery with probabilities, and update the roadmap by horizon.

## Related skills

- [requirements-discovery-and-solution-design](../requirements-discovery-and-solution-design/SKILL.md) for deciding what to build.
- [technical-debt-assessment-and-prioritization](../technical-debt-assessment-and-prioritization/SKILL.md) for prioritizing technical debt.
- [engineering-metrics-and-delivery-performance](../engineering-metrics-and-delivery-performance/SKILL.md) for delivery pace and quality.
- [customer-feedback-and-voice-of-customer](../customer-feedback-and-voice-of-customer/SKILL.md) for evidence-backed backlog input.
- [product-prioritization-and-roadmapping](../product-prioritization-and-roadmapping/SKILL.md) for deciding backlog scope and order before estimation.

In a partial installation, apply equivalent minimum checks and record open items.
