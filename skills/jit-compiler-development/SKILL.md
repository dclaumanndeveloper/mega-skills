---
name: jit-compiler-development
description: "Use when developing a just-in-time (JIT) compiler for a bytecode runtime with hot path detection, native code caching and interpreter fallback. Use para criar compiladores JIT com compilação dinâmica, cache de código nativo e retorno ao interpretador."
---

# JIT compiler development

## Part 1 — Analysis and planning

1. Identify the interpreter, instruction set, value ranges, observable effects and error semantics. Profile representative programs and count hot functions or blocks.
2. Define intermediate representation (IR), control flow, guards and interpreter state at each exit. Compare LLVM and Cranelift for target support, startup cost and code quality.
3. Estimate the reuse needed to amortize compilation. Set limits for compilation time, generated code, cache size and memory. Keep the interpreter as an independent correctness oracle.
4. Define trust boundaries. Verify bytecode before lowering. Use maintained backends and external isolation for untrusted workloads.

In **read-only mode**, write only reports. Do not execute submitted programs. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and tests

1. Count executions and promote eligible hot units. Lower verified operations to typed IR. Fold constants only when overflow, exceptions and evaluation order remain equivalent.
2. Guard specialization assumptions. Resume at a mapped interpreter location on guard failure. Restart only pure blocks with no observable side effects.
3. Key cached artifacts by immutable program, assumptions, runtime version and target. Bound and evict entries safely. Avoid reusing stale code after runtime changes.
4. Compare results and errors against the interpreter over generated cases, numeric boundaries, unsupported instructions, backend failures and eviction. Check resource limits on both paths.
5. Benchmark compilation plus first call, steady-state cached execution and interpretation separately. Report validation overhead, workload, variance and regressions. Avoid hardware-dependent speed thresholds in CI.

## Executable reference

Keep the sibling MSV1 VM installed. In `scripts/` with a fresh Python 3.12 environment run `python -m pip install -r requirements.txt`, `python -B test_jit.py` and `python -B benchmark.py`.
Runtime promotes on call three by default. It caches 16 programs per single-threaded instance. It translates straight-line signed i64 arithmetic to Wasm and uses Wasmtime with Cranelift. Unsupported control flow and out-of-range intermediates stay interpreted.
The benchmark forces immediate promotion. It compares public calls for 1 and 64 additions using medians of five batches of 500. The VM verifies every call. The JIT reuses verification and can fold constants. Short programs can be slower even after warm-up.

## Delivery

Deliver the compiler, eligibility rules, fallback paths, tests, benchmark and limitations. For a full review or audit generate technical reports in `.md` and `.pdf` following project-review-router. In a partial installation, install the sibling VM or adapt its verifier and interpreter interfaces. Render Markdown to PDF with summary, evidence, severity, actions and limits.

### Example

Execute the same MSV1 program for 7 times 6 four times. Check the result 42 and one compilation. Insert a CALL and verify interpreter fallback.

## Related skills

- [virtual-machine-and-bytecode-development](../virtual-machine-and-bytecode-development/SKILL.md)
- [compiler-and-transpiler-development](../compiler-and-transpiler-development/SKILL.md)
- [webassembly-development-and-integration](../webassembly-development-and-integration/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
