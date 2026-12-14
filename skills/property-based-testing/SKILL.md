---
name: property-based-testing
description: "Use when testing business invariants with generated inputs or modeling stateful operation sequences. Use ao implementar testes baseados em propriedades para regras de negócio e fluxos com estado."
---

# Property-based testing

## Part 1 — Review and planning

1. Review contracts, business rules, and existing tests. Identify observable properties such as preserving records through conversion, idempotency, and conserving balances during a fee-free transfer.
2. Define valid and invalid domains, boundaries, and expected outcomes. Base assertions on specifications, relationships between operations, or independent reference models.
3. For stateful workflows, map the initial state, operations, preconditions, and transitions. Specify invariants that must hold after each step and which rejected operations must leave state unchanged.
4. Choose a tool compatible with the test runner, such as Hypothesis or fast-check. Define how to reproduce and shrink failures and set a CI time budget. For diagnostic requests, deliver the property map and plan before changing the suite.

## Part 2 — Implementation and testing

1. Build generators that represent the domain and reach boundary values. Generate invalid cases separately when rejection is part of the contract. Check behavior through the project's normal interfaces.
2. For stateful workflows, generate sequences and run each from an isolated state. Compare outcomes and observable state against the reference model or invariants, including after rejected operations.
3. Let the tool shrink failing inputs and sequences. Record the smallest observed counterexample, the seed or replay path supported by the tool, the version, and the command. Preserve relevant examples as regression tests where needed.
4. Run the existing example tests and the new suite. Set CI limits on case count, runtime, and sequence length. Verify that known counterexamples remain reproducible and record out-of-scope cases.
5. Deliver the properties covered, generators, test evidence, and instructions for reproducing and investigating failures.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For currency conversion, check that a round trip preserves the amount within tolerance and that reordering a list preserves its total. Generate boundary inputs, let the tool shrink failures, and save the resulting case as a regression test.

## Related skills

- [automated-regression-testing](../automated-regression-testing/SKILL.md) for integrating checks into the regression suite.
- [mutation-testing-and-assertion-quality](../mutation-testing-and-assertion-quality/SKILL.md) for assessing whether assertions catch defects.

In a partial installation, apply equivalent minimum checks and record open items.
