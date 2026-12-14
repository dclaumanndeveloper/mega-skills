---
name: automated-regression-testing
description: Use when creating or extending automated test suites, preventing regressions, or configuring CI checks required for merging. Use também para criar ou ampliar testes automatizados, prevenir regressões e configurar checks obrigatórios no CI.
---

# Automated regression testing

## Identify the stack

Inspect manifests, lockfiles, commands, suites, and CI. Reuse project frameworks. If no suite exists, choose runtime-compatible tools and start with critical workflows. For monorepos, include downstream users of shared packages in impact analysis.

## Create and verify tests

- Follow the test pyramid. Use many fast unit tests for isolated rules, fewer integration tests for boundaries such as databases and queues, and a small end-to-end suite through real entry points for critical journeys. Give each unit test one behavior and a descriptive name, and avoid order or real-clock dependencies. For visual regression, compare screenshots with an approved baseline using fixed fonts, data, and animations. Review differences before updating baselines. Choose the simplest layer that covers each behavior.
- For regressions, record input and expected behavior. Where possible, verify the test fails for the expected reason on the faulty revision and passes on the corrected revision. Report unavailable prior revisions.
- Cover relevant success, error, and boundary cases. Use test data, isolated dependencies, controllable clocks, and cleanup. Preserve isolation in parallel runs.
- Run focused tests and affected suites. For flaky failures, retain the first result even if a retry passes and investigate order, concurrency, and dependencies. If project policy supports quarantine, record ownership and criteria for returning the test to the suite.

## Integrate with CI and merging

- Use reproducible project commands and versions. Configure relevant events, including PRs and merge queues when used. Run untrusted code without privileged credentials.
- Determine scope inside a workflow that runs for every required event. Emit a final check with a stable name. Allow documented out-of-scope work to pass and fail when mandatory tests fail, are canceled, or are missing. Include consumers of shared libraries.
- Confirm the actual CI check name before requiring it in branch protection or rulesets. When authorized, set the rule and verify that failing tests block merges and passing tests satisfy it.
- If a runner or repository access is unavailable, validate commands and configuration locally. Record remote execution and activation of merge rules as pending when unverified.

## Deliverables

Deliver scenarios, commands, revisions, and per-suite results. Record flaky failures, limitations, and the state of merge protection.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If a PR changes a shared library, test the library and its consumers. For an out-of-scope documentation-only PR, still emit the final check and record that tests were unnecessary.

## Related skills

- [test-driven-development](../test-driven-development/SKILL.md) for test-driven implementation.
- [qa-planning-and-exploratory-testing](../qa-planning-and-exploratory-testing/SKILL.md) for QA planning, manual exploration, and defect triage.
- [combinatorial-testing-and-coverage](../combinatorial-testing-and-coverage/SKILL.md) for selecting combinations in large configuration matrices.
- [changed-code-test-coverage](../changed-code-test-coverage/SKILL.md) for measuring coverage of PR changes.

In a partial installation, apply the equivalent minimum checks and record any pending work.
