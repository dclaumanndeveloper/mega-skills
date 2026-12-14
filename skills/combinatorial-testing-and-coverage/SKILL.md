---
name: combinatorial-testing-and-coverage
description: "Use when configuration combinations make exhaustive testing impractical and you need pairwise or higher-order interaction coverage. Use para reduzir matrizes de teste com cobertura combinatória por pares ou por grupos de fatores."
---

# Combinatorial testing and coverage

## Part 1 — Review and planning

1. Define the behavior to verify and inventory factors such as browser, locale, plan, payment method, and feature flag. List supported levels and document each constraint with its source. A combination that is costly or unavailable in CI remains a coverage gap if the product supports it.
2. Start with pairwise coverage of legal interactions. Require higher-order combinations or pinned scenarios where past defects, business rules, or risk justify them. Keep mandatory boundary cases and expected rejections explicit.
3. Assign expected outcomes from requirements or an independent oracle. For a read-only review, deliver the factor model, constraints, required scenarios, and planned coverage.

## Part 2 — Implementation and validation

1. Version the model and generate a reproducible matrix with a pinned generator and seed where applicable. Include required rows and stable case IDs. Use existing test entry points via [automated-regression-testing](../automated-regression-testing/SKILL.md).
2. Independently verify that each row satisfies the constraints and every required interaction appears. Count only combinations that can extend to a valid full assignment. Check that every supported level is reachable. Report uncovered combinations and any approved exclusions.
3. Run the matrix in CI and record executed, passed, failed, and skipped cases by ID. Compare planned and executed interaction coverage. Keep failures visible and treat skipped or blocked rows as unexecuted. Split expensive runs between PR and scheduled jobs only when the required coverage for each stage is explicit.
4. Validate the generator and coverage report with a small model whose valid combinations are known. Add a factor level and verify that the old matrix is flagged as incomplete. Use [property-based-testing](../property-based-testing/SKILL.md) when the goal is to validate invariants across generated inputs.
5. Deliver the model, matrix, required scenarios, CI evidence, and coverage gaps.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For checkout, cover valid pairs across platform, payment method, and coupon status. Add an explicit iOS installment-payment case with an active coupon when that three-way interaction carries known risk.

In a partial installation, use equivalent project tooling and record pending checks.
