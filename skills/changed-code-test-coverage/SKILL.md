---
name: changed-code-test-coverage
description: "Use when measuring test coverage for executable lines and branches changed in a pull request, annotating gaps, or enforcing a diff coverage policy in CI. Use para medir cobertura de linhas e ramificações alteradas, apontar lacunas no PR e validar critérios de cobertura no CI."
---

# Test coverage for changed code

## Part 1 — Review and planning

1. Identify the PR base, merge base, and tested revision. Inventory coverage formats and test suites, source mappings, and the policy for generated or excluded code. Verify that reports correspond to the source revision being compared.
2. Map changed executable lines and any attributable branches to reports. Separate covered, uncovered, non-executable, excluded, and missing instrumentation. Account for renames, deletions, and monorepo paths. Report branch coverage only where supported and traceable.
3. Prioritize gaps in critical paths such as payments and recovery. Agree on thresholds and exception ownership with the project. In a read-only review, deliver findings, measurement limitations, and proposed checks.

## Part 2 — Implementation and validation

1. Reuse the repository's coverage tools and test entry points. Collect reports from required suites or shards on the same revision. Normalize paths and combine reports using tool-supported semantics before intersecting executable locations with the PR diff.
2. Publish the covered and uncovered counts and annotate actionable gaps in the PR. Identify missing or stale reports explicitly and handle them according to CI policy. When no executable changes apply, report the check as not applicable rather than reporting a percentage.
3. Configure CI to enforce the agreed threshold and any critical branch requirements. For uncovered behavior, use [automated-regression-testing](../automated-regression-testing/SKILL.md). Use [mutation-testing-and-assertion-quality](../mutation-testing-and-assertion-quality/SKILL.md) to assess whether assertions detect incorrect behavior.
4. Validate using sample diffs and reports or a test PR. Cover an uncovered changed line, a missed branch, a renamed file, missing data, and a documentation-only change. Confirm that the expected failure clears after the relevant test runs.
5. Deliver the report, configuration, test evidence, accepted exceptions, and remaining measurement gaps.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If a refund PR adds a rejection branch, verify that the changed-code report flags it until a test executes that branch, even when repository-wide coverage is high.

In a partial installation, use equivalent repository checks and record gaps.
