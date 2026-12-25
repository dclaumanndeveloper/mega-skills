---
name: code-refactoring-and-safe-restructuring
description: "Use when restructuring existing code without changing its behavior: small reversible steps under a test safety net, characterization tests for untested code, extract, rename and move operations, automated codemods, and keeping refactoring separate from feature changes (e.g. this function is too long to touch, rename across the codebase, split a big class, clean up before adding a feature). Use para reestruturar código existente sem mudar o comportamento: passos pequenos e reversíveis sob uma rede de testes, testes de caracterização para código sem testes, extrair, renomear e mover, codemods automatizados e a separação entre refatoração e mudança de funcionalidade (p. ex.: função longa demais para mexer, renomear em todo o código, dividir uma classe grande, limpar antes de acrescentar uma funcionalidade)."
---

# Safe code refactoring and restructuring

To detect recurring violations automatically with custom lint rules, use [custom-linter-and-static-analysis](../custom-linter-and-static-analysis/SKILL.md).

## Part 1 — Review and planning

1. Define an observable objective, such as reducing the cost of an upcoming change, removing duplication, separating responsibilities, or preparing an extension point. Record the allowed scope and the behavior, public API, performance, and data formats to preserve.
2. Review target code, callers and dependents, existing test coverage, and recent changes and defects. Identify problems such as long functions, overloaded classes, coupling, and repeated conditionals. Focus on issues that impede the current task.
3. Check coverage of the affected behavior. Plan characterization tests for uncovered behavior, including existing defects. Record where tests are impractical and the associated risk.
4. Break the work into small, independent steps with expected results and rollback points. Identify steps suitable for automated refactoring or AST-based codemods and those that require manual edits.
5. Deliver the objective, ordered steps, required tests, and acceptance criteria. Stop at the report for analysis-only requests.

## Part 2 — Execution and validation

1. Add characterization tests around uncovered boundaries before editing. Verify that they pass against current code and fail when behavior is deliberately changed.
2. Apply one step at a time and keep tests passing. Extract, rename, move, inline, replace conditionals with polymorphism, or introduce a parameter or interface as needed. Prefer automated IDE or AST operations for bulk edits and review the generated diff.
3. For changes across many files, use a deterministic codemod with input and output examples. Run it on a sample before applying it broadly, and keep it in the change history. Preserve legacy public signatures through a compatibility layer until callers migrate. Check with [api-contract-compatibility](../api-contract-compatibility/SKILL.md).
4. Separate refactoring from behavior changes in reviewable commits or PRs. Record defects or features found along the way and handle them separately with their own tests.
5. Run the full suite, type checks, and style checks, plus benchmarks or compatibility tests where performance or contracts are at risk. For high-risk changes, compare before-and-after inputs and outputs with [differential-testing-and-migration-validation](../differential-testing-and-migration-validation/SKILL.md).
6. Deliver the restructured code, added tests, summary of steps and commits, evidence of unchanged behavior, and reasons for anything left out.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Before adding a rule to a 300-line function, characterize its main inputs with tests. Extract smaller functions one at a time, run tests after each step, and commit the refactoring separately before implementing the new rule.

## Related skills

- [test-driven-development](../test-driven-development/SKILL.md) for the test cycle that supports refactoring.
- [technical-debt-assessment-and-prioritization](../technical-debt-assessment-and-prioritization/SKILL.md) for deciding what to refactor.
- [differential-testing-and-migration-validation](../differential-testing-and-migration-validation/SKILL.md) for comparing behavior before and after.
- [incremental-legacy-modernization](../incremental-legacy-modernization/SKILL.md) for restructuring systems incrementally.
- [code-review-and-pr-feedback](../code-review-and-pr-feedback/SKILL.md) for reviewing the change.
- [typescript-strict-typing](../typescript-strict-typing/SKILL.md) for tightening types and compiler settings in TypeScript code.

In a partial installation, apply equivalent minimum checks and record open items.
