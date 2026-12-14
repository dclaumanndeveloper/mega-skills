---
name: flaky-test-diagnosis-and-remediation
description: "Use when diagnosing or fixing intermittent unit, integration, or browser end-to-end tests (e.g. flaky test, intermittent failures, fails only in CI, passes on rerun). Use ao diagnosticar e corrigir testes intermitentes no ambiente local ou no CI (p. ex.: teste instável, falhas intermitentes, falha só no CI, passa ao reexecutar)."
---

# Diagnosing and fixing flaky tests

## Part 1 — Reading and planning

1. Read the runner reports, logs and CI artifacts. Compare passing and failing runs on the same commit. Record the test, the attempt, the command, the seed, the order, the parallelism and the relevant versions.
2. Reproduce in the test environment, varying one factor at a time. Compare the test in isolation with the suite, serial with parallel execution and, for browser tests, the browsers and configurations that showed failures.
3. Investigate shared state, clocks, randomness, races, external dependencies and environment differences. Classify the likely cause among application code, test and infrastructure, and record the evidence available.
4. Deliver a report with reproduction steps, observed frequency and prioritized fixes. For review requests, stop at this step.

In **read-only mode**, deliver the flaky tests, likely causes and reproduction evidence in the format `Severity | Origin | Evidence | Applicability/State | Recommended action`, without changing the project.

## Part 2 — Implementation and testing

1. In unit tests, isolate global state and restore mocks, timers and environment changes. Control the clock or randomness when they are part of the scenario. In integration tests, isolate records and resources per run and wait for the dependencies' real readiness.
2. In end-to-end tests, isolate session and data per test. Use stable selectors and wait for observable conditions of the interface or system contracts. Capture logs, traces or screenshots on failures, with sensitive data protected.
3. Fix the demonstrated cause and preserve the assertions that cover the behavior. When the source is in the application or infrastructure, fix the responsible component. Use retries for diagnosis and report the first attempt's result separately.
4. Run the isolated scenario, the relevant suite and repetitions in serial and in parallel under the conditions in which the failure appeared. Compare the results with the baseline, stating the episodes observed and the number of runs. Record the conditions that went unvalidated.
5. Deliver the changes, the before and after evidence and the reproduction commands. If a test is temporarily quarantined with authorization, record the owner, the deadline and the condition for returning it to the suite.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If an integration test fails once in ten, run it in a loop recording the seed and order, find the timing or shared-state dependency, fix the cause and confirm with many runs.

## Related skills

- [automated-regression-testing](../automated-regression-testing/SKILL.md) to structure the suite and the CI checks.
- [reproducible-development-environments](../reproducible-development-environments/SKILL.md) to align environments and dependencies.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
