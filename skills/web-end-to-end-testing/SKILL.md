---
name: web-end-to-end-testing
description: "Use when designing, stabilizing, or running browser-based end-to-end tests for web applications locally or in CI, with tools such as Playwright or Cypress (e.g. Playwright or Cypress tests, test the whole site like a user, browser tests failing in CI). Use para projetar, estabilizar e executar testes de ponta a ponta de aplicações web no navegador, localmente ou no CI (p. ex.: testes com Playwright ou Cypress, testar o site como um usuário, testes de navegador no pipeline)."
---

# Web end-to-end testing

This skill covers tests that drive a **web application in a browser**. See `../mobile-end-to-end-testing/SKILL.md` for mobile tests, `../automated-regression-testing/SKILL.md` for regression strategy, and `../browser-monitoring/SKILL.md` for synthetic production checks.

## Part 1 — Reading and assessment

1. Identify the application, target browsers and devices, existing test tool, and highest-value journeys such as sign-in, registration, purchases, administration, and critical integrations. Record current coverage, flaky failures, and CI runtime.
2. Reserve end-to-end tests for a few critical flows. Cover other behavior with unit, integration, and component tests. Record what each test proves and what a lower-cost test layer can verify.
3. Inventory test data, accounts, external services, email, payments, clocks, and randomness. Check for an isolated environment and synthetic data, and identify any tests that call third-party or production services.

In **read-only mode**, deliver a matrix using `Journey | Current coverage | Preferred test layer | Flakiness risk` and record findings using `Severity | Source | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Test user behavior with stable selectors such as accessible roles and dedicated test attributes. Avoid style classes and HTML structure. Use the tool's automatic waits and assert observable outcomes.
2. Create isolated data through an API or fixture, with unique accounts and identifiers, and clean up afterward. Reuse authentication state for journeys outside sign-in. Keep tests independent and safe to run in parallel.
3. Simulate external or unstable dependencies such as payments, email, and clocks with `../integration-test-dependencies/SKILL.md`. Keep a small set of checks against real integrations in staging. Keep destructive flows and real credentials out of production tests.
4. Run CI with pinned browsers, controlled parallelism, limited retries, and diagnostic videos, traces, or screenshots retained only for failures and free of sensitive data. Investigate intermittent failures with `../flaky-test-diagnosis-and-remediation/SKILL.md`.
5. Introduce a known regression in a test environment and confirm the test fails for the expected reason. Run the suite repeatedly and measure flakiness and total runtime. Track critical journey coverage and add accessibility checks with `../accessibility-audit-and-remediation/SKILL.md` where applicable.

## Deliverables

Deliver the suite, CI configuration, data and isolation policy, measured flakiness rate, and runtime. Record uncovered browsers, journeys, and integrations.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For checkout, create a product and account through an API, simulate the payment provider, drive the interface using role-based selectors, and confirm the order completes. Run the suite ten times in CI before making it a required check.

## Related skills

- [cross-browser-and-device-compatibility](../cross-browser-and-device-compatibility/SKILL.md) for browser and device support policy and test matrices.

In a partial installation, apply the equivalent minimum checks and record any pending work.

[visual-regression-testing](../visual-regression-testing/SKILL.md) for screenshot comparisons across complete journeys.
