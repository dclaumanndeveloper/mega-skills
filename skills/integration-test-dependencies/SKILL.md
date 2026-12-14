---
name: integration-test-dependencies
description: "Use when isolating integration test dependencies with disposable services, API simulations or consumer-driven contract tests with test doubles. Use ao configurar bancos e filas descartáveis, simular APIs externas ou verificar contratos entre consumidor e provedor com dublês de teste em testes de integração."
---

# Isolated dependencies for integration tests

## Part 1 — Review and planning

1. Review the runner, CI pipeline, and integrations exercised by the suite. For each dependency, record its version, contract, covered scenarios, and state that must be isolated.
2. Use real disposable services when tests depend on the behavior of a database, queue, or another service available as an image. Identify external APIs to simulate and how to verify the simulation against the provider contract.
3. Plan resource lifecycles, readiness, test data, parallelism, time limits, and diagnostic collection. Identify differences between local and CI support.
4. Deliver the dependency matrix, coverage gaps, and validation plan. Stop here for audit requests.

## Part 2 — Implementation and testing

1. Provision disposable services with Testcontainers, Docker Compose, or the existing project tooling. Pin image versions, allocate collision-free ports, and pass assigned addresses to the application before tests start.
2. Wait for service-specific readiness checks with a time limit. Apply relevant migrations, load minimal deterministic data, and isolate the database, schema, queue, or namespace for each parallel execution unit.
3. Simulate external APIs at the HTTP boundary with versioned responses and fictional data. Verify method, route, parameters, and body format where relevant. Cover success, business errors, timeouts, unavailability, and retries defined by the contract.
4. Make unexpected requests fail visibly in tests and keep production destinations out of the test configuration. Compare the simulation with the specification or authorized checks in the provider sandbox where available.
5. Clean up resources after partial startup failures as well as normal runs. Capture useful diagnostics before cleanup. Validate the suite from a clean environment, in serial, in parallel, and in CI when available.
6. For services that integrate with each other, adopt consumer-driven contract testing, for example with Pact. Have consumers publish the interactions they depend on and providers verify them in their own suites. Block releases when the contract breaks. Use stubs, mocks, and fakes at component boundaries, exercise the behavior under test, and verify test doubles against the real contract.
7. Deliver the changes, execution commands, verified scenarios, and observed differences between simulated and real services.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To test a service that uses a database and a queue, start disposable instances per test, simulate the external API with recorded responses, and verify that tests do not depend on shared services.

## Related skills

- [automated-regression-testing](../automated-regression-testing/SKILL.md) for organizing the suite and CI checks.
- [flaky-test-diagnosis-and-remediation](../flaky-test-diagnosis-and-remediation/SKILL.md) for diagnosing intermittent failures.

In a partial installation, apply equivalent minimum checks and record open items.
