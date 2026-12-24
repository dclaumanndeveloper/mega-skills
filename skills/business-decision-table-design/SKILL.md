---
name: business-decision-table-design
description: "Use when business outcomes such as discounts, eligibility, or shipping depend on multiple conditions and need explicit precedence or effective dates. Use ao modelar e versionar tabelas de decisão de negócio."
---

# Decision tables for business rules

## Part 1 — Review and diagnosis

1. Select a decision, identify its owner, and map current rules across entry points. List inputs, units, sources, missing values, outcomes, and exceptions. Record baseline behavior and whether outcomes are communicated or persisted, as with an issued quote.
2. Model each rule with an identifier, conditions, outcome, and effective period. Specify how to handle multiple matches, such as a unique result, explicit precedence, or combined outcomes. Define no-match behavior and distinguish missing input from a valid empty outcome.
3. Review gaps, overlaps, unreachable rules, and inclusive or exclusive boundaries with the owner. Specify evaluation time, business time zone, the revision applicable to in-flight operations, and retroactive changes. In read-only mode, deliver the table, findings, and validation plan.

## Part 2 — Implementation and validation

1. Implement a pilot using an approach suited to complexity and stack, such as a table in code, declarative configuration, or DMN. Keep evaluation deterministic given inputs, timestamp, and revision. Apply side effects outside evaluation. Select a complete revision per operation and keep published revisions identifiable.
2. Record the revision, matched rule IDs, and decision rationale while minimizing sensitive data. Retain versions and outcomes for issued quotes and decisions according to policy. If reevaluation is authorized, record a new decision linked to the original.
3. Test the actual entry point with representative cases, boundary values, missing inputs, overlapping rules, and no matches. Test immediately before and at an effective-date change and verify behavior for previously issued quotes. Compare candidate and baseline revisions with equivalent inputs without triggering side effects in the comparison path. Include intentional differences in acceptance criteria.
4. Rehearse activation and rollback if rules are published independently. Check propagation and compatibility with `distributed-service-configuration`. Use `domain-state-machine-design` for transitions that consume the decision and `domain-driven-architecture` to clarify ownership.

Deliver the versioned table, evaluation contract, effective-date and precedence rules, and test results.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For discounts based on plan, volume, and date, define a table with precedence and effective periods. Version it and test overlapping conditions and date boundaries.

To implement a reusable engine with visual editing and JSON rule execution, use [business-rules-engine-development](../business-rules-engine-development/SKILL.md). In a partial installation, use the table contract and record pending integrations.
