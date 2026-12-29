---
name: compiler-and-transpiler-development
description: "Use when building or evolving a compiler, interpreter, DSL, or source-to-source transpiler: lexing, parsing, syntax trees, semantic lowering, code generation, diagnostic spans, source maps and differential tests. Use para criar ou corrigir compiladores, interpretadores, linguagens de domínio e transpiladores: lexer, parser, AST, transformação semântica, geração de código, diagnósticos e mapas de origem."
---

# Compiler and transpiler development

Use this workflow for language tools that consume a program and emit another program or executable representation, not for ordinary compiler configuration or lint diagnostics.

To integrate code analysis and navigation with editors via LSP, use [language-server-development](../language-server-development/SKILL.md).

## Part 1 — Analysis and planning

1. Identify the input language and version, target runtime or language, supported syntax, types and features, and intended behavior at each boundary. Pin the toolchain and select a trusted baseline or language specification, not just snapshots of previous output.
2. Write a grammar and semantic contract for supported constructs. Specify precedence, evaluation order, scope, binding, side effects, numeric precision and exceptional behavior. Define unsupported features and limits explicitly; reject them with stable diagnostic codes rather than silently changing meaning.
3. Map the pipeline: source, tokens, AST (abstract syntax tree), name and type resolution, intermediate representation, lowering or optimization, emission and execution. Reuse proven parsers where appropriate. Choose which passes preserve locations and when each pass validates invariants.
4. Establish diagnostic fixtures, including malformed input, unsupported syntax, nested constructs, shadowing and ambiguous precedence where applicable. Record offset units, encoding, line/column conventions and source-map expectations before designing output.

In **read-only mode**, preserve source and configuration; write only reports with severity, origin, evidence, applicability/status and recommended action.

## Part 2 — Implementation and validation

1. Construct tokens and trees with explicit node kinds and source spans. Preserve grouping, trivia and comments when round-trip fidelity is promised. Bound recursion, input size and recovery work. For malformed input, report the offending span and avoid emitting a partial artifact unless an explicit partial-output mode exists.
2. Validate binding and types before lowering. Implement small, independently testable transformations with explicit invariants. Avoid duplicating evaluations or changing evaluation order and side effects; apply optimizations only where their preconditions hold.
3. Emit target constructs through structured writers and correctly escape literals and identifiers. Never inject unchecked source as generated instructions or execute untrusted source with dynamic evaluation. For executable output, test in an isolated runtime with only the needed capabilities.
4. Map generated ranges back to original spans through every transformation. Test nested mappings, escapes, multiline text, generated-only regions and the consumer's offset convention. Distinguish a simple internal span map from a standard source-map format.
5. Reparse or verify emitted output and run it through the real target. Compare observable results, diagnostics, evaluation order and effects to an independent reference or baseline on the same inputs. Include property-based test cases and regressions; verify no silent acceptance of unsupported syntax.
6. Test deterministic output, compiler errors, memory and time budgets and relevant targets. For upgrades, compare old and new contracts and document intended differences. Require real artifact and runtime checks before promising target compatibility.

## Executable reference

Run `python3 -B skills/compiler-and-transpiler-development/scripts/test_compiler.py` from the catalog root. The dependency-free Python reference parses a tiny integer expression language, resolves external names, lowers to stack instructions, and executes them with a bounded interpreter. It emits a span for each instruction and raises diagnostics for invalid input. Tests compare supported expressions with an independent Python AST walk (no dynamic evaluation). It is not a general Python parser, optimizing compiler, standard source-map generator or production sandbox.

## Delivery

Deliver grammar, scope and semantics, compiler pipeline, diagnostic and mapping contracts, reproducible tests, target compatibility evidence and known limits. For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available or render the Markdown locally with summary, evidence, severity, actions and limits. Verify the files and report failures.

### Example

Transform a small expression language containing integers, variables, parentheses, unary minus, addition, subtraction and multiplication into stack instructions. For `2 + 3 * x` with `x = 4`, confirm the emitted program returns 14, then check that the multiplication and addition instructions map back to the corresponding operators. Reject an unknown variable at its original span. Compare generated programs to an independent expression interpreter and report mismatches as regressions.

## Related skills

- [custom-linter-and-static-analysis](../custom-linter-and-static-analysis/SKILL.md) for diagnostic rules and safe fixes, not language compilation.
- [javascript-framework-creation](../javascript-framework-creation/SKILL.md) for framework runtime, lifecycle and distribution.
- [webassembly-development-and-integration](../webassembly-development-and-integration/SKILL.md) for compiling to Wasm with existing toolchains and integrating the result.
- [differential-testing-and-migration-validation](../differential-testing-and-migration-validation/SKILL.md) for baseline equivalence.
- [property-based-testing](../property-based-testing/SKILL.md) for generated cases.

In a partial installation, apply the equivalent minimum checks and record any pending work.
- [repl-and-interactive-console-development](../repl-and-interactive-console-development/SKILL.md)
- [virtual-machine-and-bytecode-development](../virtual-machine-and-bytecode-development/SKILL.md)
- [type-system-and-inference-development](../type-system-and-inference-development/SKILL.md)
- [compiler-optimization-and-ir-development](../compiler-optimization-and-ir-development/SKILL.md)
- [compiler-backend-and-native-codegen](../compiler-backend-and-native-codegen/SKILL.md)
- [incremental-compilation-and-cache](../incremental-compilation-and-cache/SKILL.md)
