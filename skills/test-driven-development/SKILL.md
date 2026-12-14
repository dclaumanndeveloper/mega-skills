---
name: test-driven-development
description: "Use when developing a new feature or changing legacy code with a red-green-refactor cycle. Use ao desenvolver funcionalidades novas ou alterar código legado de forma guiada por testes."
---

# Test-driven development (TDD)

## Part 1 — Reading and planning

1. Read the acceptance criteria, entry points, existing tests, and test runner commands. Turn each requirement into an observable outcome and pick the narrowest test level that exercises the relevant contract.
2. Break new features into small, verifiable behaviors. For legacy code, identify callers, existing data, and behaviors to preserve. Where coverage is missing, plan characterization tests to capture current behavior and confirm which behaviors should change.
3. Run the relevant suite to establish a baseline. Record existing failures and unavailable dependencies. For planning requests, deliver the priority test cases and stop here.

## Part 2 — Implementation and validation

1. **Red.** Write a test for the next behavior through the normal interface. Run it and confirm that it fails for the expected reason. Fix setup, test discovery, or fixture problems before interpreting the failure. For legacy code, first confirm that characterization tests pass for the behaviors you need to preserve.
2. **Green.** Make the smallest change that satisfies the requirement and preserves existing contracts. Run the new test and related tests. Repeat the cycle for relevant boundary values and error paths.
3. **Refactor.** With the tests passing, simplify the code and tests while preserving behavioral assertions. Rerun the affected checks. If legacy code is hard to isolate, introduce a small point where a dependency can be substituted and confirm that the original flow still works.
4. Validate the final flow and the relevant suite. Deliver the tests, implementation, and commands and results that show the initial failure and the passing test after the change. Report any checks still pending.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a discount rule, write a failing test, implement the minimum needed to pass, refactor while the tests are green, and repeat for the next case, starting with boundary cases.

## Reference and related skills

- [Superpowers — Test-Driven Development](https://github.com/obra/superpowers/tree/main/skills/test-driven-development) for the red, green, and refactor cycle.
- [automated-regression-testing](../automated-regression-testing/SKILL.md) to structure the regression suite.
- [incremental-legacy-modernization](../incremental-legacy-modernization/SKILL.md) for staged structural changes.
- [code-refactoring-and-safe-restructuring](../code-refactoring-and-safe-restructuring/SKILL.md) to restructure existing code in small steps.

In a partial installation, apply the equivalent minimum checks and record any pending work.
