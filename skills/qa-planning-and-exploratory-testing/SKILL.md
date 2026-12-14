---
name: qa-planning-and-exploratory-testing
description: "Use when planning risk-based software QA, running manual exploratory sessions, triaging defects, or retesting fixes. Use para planejar QA por risco, conduzir testes exploratórios manuais, triar defeitos e revalidar correções."
---

# QA planning and exploratory testing

## Part 1 — Review and planning

1. Identify the change, its acceptance criteria, target build, and affected journeys. Map roles, platforms, integrations, feature flags, and relevant data states. Record missing or ambiguous expectations and confirm them with the responsible owner.
2. Prioritize journeys by user impact and likelihood of failure. Create a coverage matrix with journey, risk, acceptance criterion, environment, test data, and expected outcome. Include representative success, error, interruption, and recovery paths.
3. Write time-boxed exploration charters with an objective, scope, setup, and questions to investigate. Identify work requiring a human tester, device, account, or environment. For a read-only review, deliver the plan and coverage gaps without changing the project or test data.

## Part 2 — Execute, triage, and retest

1. Run authorized sessions using test accounts and synthetic data. Record the build, environment, relevant flags, and observations. Mark each planned check as passed, failed, blocked, or not run. Preserve sanitized evidence and distinguish unexpected observations from confirmed defects.
2. For each defect, capture preconditions, minimal reproduction steps, expected and observed results, reproducibility, and impact. Link related reports and check for duplicates. Record severity from impact and agree on priority with the responsible owner.
3. Retest against the build that includes the fix. Repeat the original case and check adjacent journeys. Record evidence before closing or reopening the defect. Send stable, repeatable cases to [automated-regression-testing](../automated-regression-testing/SKILL.md).
4. Deliver the QA plan, coverage matrix, session evidence, prioritized defects, retest outcomes, and residual risks. Send the evidence and open blockers to [release-readiness-review](../release-readiness-review/SKILL.md).

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a checkout change, explore interrupted payment, returning to the cart, and retrying after a decline with test data. Document any lost cart state with the build and reproduction steps, then verify the fix on the updated build.

[user-acceptance-testing](../user-acceptance-testing/SKILL.md) for business sign-off with user representatives.

In a partial installation, use equivalent project checks and record pending work.
