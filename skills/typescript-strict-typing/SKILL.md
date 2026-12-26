---
name: typescript-strict-typing
description: "Use when adopting or tightening strict TypeScript: tsconfig strict options, removing any, narrowing and type guards, validating untyped input at runtime, discriminated unions, and typed API boundaries (e.g. enable strict mode, too many any, type error I cannot fix, as casts everywhere, migrate JavaScript to TypeScript). Use para adotar ou endurecer TypeScript estrito: opções strict do tsconfig, eliminar any, estreitamento de tipos, validação de entrada em tempo de execução, uniões discriminadas e fronteiras de API tipadas (p. ex.: ligar o modo strict, any demais, erro de tipo que não resolvo, casts com as por toda parte, migrar JavaScript para TypeScript)."
---

# Strict TypeScript typing

For application-level Node runtime, streams and cancellation use [nodejs-runtime-and-streams](../nodejs-runtime-and-streams/SKILL.md).

This skill covers **the type system and compiler settings**. Use [code-refactoring-and-safe-restructuring](../code-refactoring-and-safe-restructuring/SKILL.md) for behavior-preserving restructuring, [api-contract-compatibility](../api-contract-compatibility/SKILL.md) for contracts shared with other consumers, [react-component-composition](../react-component-composition/SKILL.md) for component APIs, and [llm-structured-outputs-and-tool-contracts](../llm-structured-outputs-and-tool-contracts/SKILL.md) for model outputs.

To detect recurring violations automatically with custom lint rules, use [custom-linter-and-static-analysis](../custom-linter-and-static-analysis/SKILL.md).

## Part 1 — Reading and planning

1. Read `tsconfig.json` and every extended or per-package config. Record `strict` and its members, `noUncheckedIndexedAccess`, `exactOptionalPropertyTypes`, `noImplicitOverride`, `useUnknownInCatchVariables`, module and target settings, the TypeScript version, and how the build, tests, and editor invoke the compiler.
2. Run `tsc --noEmit` and count errors by rule and by directory. Count `any`, `as` casts, `@ts-ignore`, `@ts-expect-error`, and non-null assertions (`!`) to get a baseline.
3. Identify the boundaries where untyped data enters: HTTP bodies, query strings, storage, environment variables, message queues, `JSON.parse`, and third-party libraries without types.
4. Plan the migration by package or folder. Turn flags on one at a time, or use a separate stricter config for migrated paths, so the main branch stays green.

In **read-only mode**, deliver the baseline and plan as `Severity | Source | Evidence | Applicability/Status | Recommended action` and leave the code untouched.

## Part 2 — Implementation and validation

1. Replace `any` with `unknown` at boundaries and narrow with type guards, `in` checks, `typeof`, and exhaustive `switch` statements. Use a `never` check so adding a union member breaks the build where it is unhandled.
2. Validate external data at runtime with a schema library or hand-written guards, and derive the static type from the schema so the two cannot drift. Do not use `as` to claim a shape that was never checked.
3. Model states with discriminated unions instead of optional fields that must be set together. Use `readonly`, `as const`, and `satisfies` to keep literal types and catch typos without widening.
4. Type function signatures, public exports, and error results explicitly. Use generics with constraints rather than `any`, and avoid overloads and conditional types that are harder to read than the problem they solve.
5. For each remaining suppression, use `@ts-expect-error` with a reason so it fails when the underlying issue is fixed. Add a lint rule or CI check that blocks new `any` and unexplained suppressions, and track the count.
6. Verify with `tsc --noEmit`, the test suite, and the linter. Confirm that runtime behavior did not change, and that emitted declarations (`.d.ts`) stay compatible for library consumers.

## Deliverables

Deliver the compiler configuration changes, before-and-after error and `any` counts, the boundary validation added, remaining suppressions with reasons, and the CI rule that keeps the codebase strict.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To turn on `strict` in a 200-file Node API, start with `strict` for new and migrated folders, type `req.body` as `unknown`, validate it with a schema, derive the handler's input type from that schema, fix the resulting errors per folder, and add a CI check that fails on new `any`.

## Related skills

- [code-refactoring-and-safe-restructuring](../code-refactoring-and-safe-restructuring/SKILL.md) for changing structure without changing behavior.
- [api-contract-compatibility](../api-contract-compatibility/SKILL.md) for checking that typed contracts stay compatible.
- [react-component-composition](../react-component-composition/SKILL.md) for typing component props and composition.
- [llm-structured-outputs-and-tool-contracts](../llm-structured-outputs-and-tool-contracts/SKILL.md) for validating model output against schemas.

In a partial installation, apply the equivalent minimum checks and record any pending work.
