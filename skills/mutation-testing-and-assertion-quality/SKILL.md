---
name: mutation-testing-and-assertion-quality
description: "Use when diagnosing weak assertions, running mutation tests, or integrating mutation testing into CI. Use ao medir a qualidade das asserções, melhorar testes ou configurar análise de mutação no CI."
---

# Mutation testing and assertion quality

## Part 1 — Review and planning

1. Review the suite, runner configuration, and CI. Identify critical business rules and choose an initial scope with the relevant source files and tests. Choose a tool compatible with the stack, such as Stryker, PIT, or mutmut.
2. Confirm the original suite passes before measuring mutations. Run tools that modify files in a disposable environment and protect work in progress. Record the commit, tool version, scope, duration, and configuration.
3. Distinguish killed, surviving, uncovered, and invalid mutants, and record timeouts. Inspect survivors for gaps in testing or potentially equivalent mutations. Document the affected behavior and evidence for each relevant finding.
4. Deliver a report with the baseline, the tool's metric definition, limitations, and prioritized improvements. Stop at the report for diagnostic requests.

## Part 2 — Implementation and testing

1. Strengthen tests around expected behavior. Cover boundary values, error paths, and observable effects. Reuse the testing infrastructure and keep assertions focused on details relevant to the contract.
2. Run the original suite and repeat mutation testing with the same scope, parameters, and tool version. Compare detection and runtime. Document justified exclusions and investigate timeouts and flaky results separately.
3. Configure CI within the available budget. Use incremental analysis on pull requests when the tool can identify affected tests and modules. Broaden the scope when that selection is insufficient and schedule a more comprehensive run when practical.
4. Publish the report as a CI artifact. If an approved threshold is required, base it on the initial results and specify how to handle infrastructure failures, incomplete reports, and scope changes.
5. Deliver the updated tests, CI configuration, before-and-after comparison, and reproduction commands. Identify modules and conditions outside the validation scope.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If a function has high coverage but few tests fail when its behavior changes, run mutation testing, inspect the surviving mutants, strengthen the assertions, and add the check to CI.

## Related skills

- [automated-regression-testing](../automated-regression-testing/SKILL.md) for structuring the regression suite.
- [flaky-test-diagnosis-and-remediation](../flaky-test-diagnosis-and-remediation/SKILL.md) for investigating intermittent results.

In a partial installation, apply equivalent minimum checks and record open items.
