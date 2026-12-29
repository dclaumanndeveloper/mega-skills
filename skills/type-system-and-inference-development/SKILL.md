---
name: type-system-and-inference-development
description: "Use when designing type systems, static type checkers, generic constraints and type inference for custom languages. Use para criar sistemas de tipos, verificadores estáticos, inferência de tipos e unificação para linguagens próprias."
---

# Type systems and inference

## Part 1 — Analysis and planning

1. Inspect the language specification, parser, AST, symbol table, runtime and target instructions. Identify which checks must run before code generation.
2. Choose static, dynamic or gradual typing. Specify primitive and compound types, equality, subtyping, conversions, nullability and runtime checks at dynamic boundaries.
3. Define binding scope, type variables, generic arity, instantiation, generalization and constraints. Distinguish unknown names from known names with missing annotations.
4. Collect accepted and rejected programs with expected types and error locations. Set limits on nesting, constraint count and analysis time.

In **read-only mode**, write only reports. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and tests

1. Resolve names before inference. Generate constraints from expressions, operators and function signatures. Retain source spans for both sides of each constraint.
2. Instantiate fresh variables per generic call. Resolve substitutions, check constructor arity and reject infinite types with an occurs check. Discard failed solver state.
3. Validate inferred results against target capabilities before lowering. Preserve runtime guards at external boundaries. Never silently coerce incompatible operands.
4. Publish versioned LSP diagnostics using negotiated positions. Report expected and actual types, suggest valid corrections and clear stale errors after edits.
5. Test positive and negative cases, generic independence, recursive constraints, Unicode positions and rejection before emission. Run existing compiler and runtime regressions.

## Executable reference

Keep the sibling compiler installed. From `scripts/` run `python3 -B test_checker.py` and `python3 -B checker.py` with Python 3.10+.
Declare external names with INT, BOOL or None for inference. Use analyze for the inferred type and environment. Use compile_checked for the integer target. The example adds generic id(expr) and exposes structured types and signatures through a Python API.
Use publish with a UTF-16 LSP server notification callback and the current document version. The demo has no editor transport, subtyping or gradual runtime. The original compiler entry point remains available independently.

## Delivery

Deliver typing rules, checker, diagnostics, test evidence and unsupported cases. For a full review or audit generate technical reports in `.md` and `.pdf` following project-review-router. In a partial installation, install the sibling compiler or adapt the AST and lowering interface. Render Markdown to PDF with summary, evidence, severity, actions and limits.

### Example

Infer Int for x in `id(x) * 6`. Execute with x set to 7 and confirm 42. Declare x as Bool and verify that the diagnostic points to x before any instructions are emitted.

## Related skills

- [compiler-and-transpiler-development](../compiler-and-transpiler-development/SKILL.md)
- [language-server-development](../language-server-development/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
