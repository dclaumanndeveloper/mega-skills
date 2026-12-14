---
name: systematic-bug-diagnosis
description: "Use when diagnosing application bugs and validating fixes with regression tests. Use ao investigar bugs de aplicação, documentar a causa e validar correções."
---

# Systematic bug diagnosis

## Part 1 — Reading and diagnosis

1. Identify expected and observed behavior, impact, environment, and version. Review contracts, code, and tests for the affected path. Collect evidence without exposing personal data or secrets.
2. Reproduce through the normal entry point with representative data in a test environment. Record commands, inputs, initial state, and outcomes. For intermittent failures or unavailable access, document verified conditions and what remains unknown.
3. Trace state and data across components until you find the first divergence. Compare with a successful run. With a reliable revision range, consider bisecting in an isolated checkout.
4. Test one hypothesis at a time with a check that can confirm or rule it out. Deliver a report with reproduction, expected and observed behavior, evidence, confirmed cause or hypothesis, impact, and proposed fix. For diagnosis requests, stop after the report.

## Part 2 — Implementation and testing

1. Add a regression test through the entry point that exhibits the bug. Verify it fails for the expected reason before the fix. If required infrastructure is unavailable, use the closest reproducible evidence and state the limitation.
2. Fix the cause in the responsible component with the smallest change that preserves existing contracts. For persistent effects or partial results, address state consistency and potential reprocessing within authorized scope.
3. Run the regression test, related tests, and original reproduction where possible. Compare outcomes and resume diagnosis with the new evidence if the failure persists.
4. Deliver the fix, demonstrated cause, commands, before-and-after results, and unverified items.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If an order is charged twice, reproduce with test data, trace the first divergence, write a test that fails for the expected reason, fix the cause, and confirm that the test passes.

## Reference and related skills

- [Superpowers — Systematic Debugging](https://github.com/obra/superpowers/tree/main/skills/systematic-debugging) for evidence-driven investigation. This skill adds reporting and validation through normal project entry points.
- [automated-regression-testing](../automated-regression-testing/SKILL.md) for organizing regression tests.

In a partial installation, apply the equivalent minimum checks and record any pending work.
