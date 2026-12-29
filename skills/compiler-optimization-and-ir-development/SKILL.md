---
name: compiler-optimization-and-ir-development
description: "Use when implementing compiler optimization passes, intermediate representations (IR), control flow graphs and SSA. Use para criar passes de otimização de compiladores, representação intermediária, propagação de constantes e eliminação de código morto."
---

# Compiler optimization and intermediate representations

## Part 1 — Analysis and planning

1. Identify the compiler, target, baseline interpreter and observable behavior. Record overflow, exceptions, evaluation order, aliasing, I/O and resource budgets.
2. Choose a typed IR. Split blocks at entries, branch targets and terminators. Build the control flow graph (CFG), including exceptional exits and call continuations.
3. For static single assignment (SSA), compute dominance, insert phi nodes at live joins and rename definitions. Track source positions, uses and effects.
4. Specify each pass's preconditions, preserved analyses, invalidations and cost model. Keep an unoptimized execution path and representative workloads.

In **read-only mode**, write only reports. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and tests

1. Verify types, dominance, phi inputs and terminators before and after changes. Recompute stale analyses. Bound iteration and code growth.
2. Propagate constants across executable edges. Fold only with target arithmetic. Simplify branches, repair phi inputs and remove unreachable blocks.
3. Reuse dominating pure expressions with equivalent operands and memory state. Start liveness at results, effects and possible traps before deleting unused definitions.
4. Hoist loop invariants only when safe on zero iterations. Bound unrolling and inlining, rename locals and preserve call semantics. Keep the original program if proof or budgets fail.
5. Compare baseline and optimized results, errors and effects. Test generated programs, joins, loops, calls, overflow, nontermination and idempotence. Report optimization time separately from runtime and instruction count.

## Executable reference

Install the sibling compiler and MSV1 VM. From `scripts/` with Python 3.10+ run `python3 -B optimizer.py`, `python3 -B test_optimizer.py` and `python3 -B benchmark.py`.
MSV1 resolves external values before optimization. The example builds instruction edges and single-assignment definitions along one known path. It reuses pure expressions and follows calls and loops for up to 128 steps. Only a proven, encodable result replaces a longer program.
This is bounded specialization without general SSA joins. It preserves integer results and VM errors, excluding instruction traces. The benchmark includes verification per execution and reports medians of five batches of 500.

## Delivery

Deliver the IR contract, pass order, invariants, differential tests, benchmarks and limits. For a full review or audit generate technical reports in `.md` and `.pdf` following project-review-router. In a partial installation, install both dependencies or adapt the IR to the target verifier and interpreter. Render Markdown to PDF with summary, evidence, severity, actions and limits.

### Example

Compile `(x+2)*(x+2)` with x fixed at 5. Check that both operands reuse the same definition, the result remains 49 and the program shrinks from eight instructions to two.

## Related skills

- [compiler-and-transpiler-development](../compiler-and-transpiler-development/SKILL.md)
- [virtual-machine-and-bytecode-development](../virtual-machine-and-bytecode-development/SKILL.md)
- [jit-compiler-development](../jit-compiler-development/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
