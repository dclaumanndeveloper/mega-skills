---
name: webassembly-development-and-integration
description: "Use when compiling code to WebAssembly or integrating Wasm modules in browsers, servers, or edge runtimes: toolchain, JS interop, memory, performance, size, and sandbox security. Use para compilar código para WebAssembly ou integrar módulos Wasm em navegadores, servidores e edge: toolchain, interoperação com JS, memória, desempenho, tamanho e segurança."
---

# WebAssembly development and integration

This skill covers **Wasm modules** written in Rust, C/C++, Go, AssemblyScript, or other languages and their integration with the host. See `../frontend-performance-optimization/SKILL.md` for general frontend performance, `../application-profiling/SKILL.md` for profiling, `../untrusted-code-execution-sandboxing/SKILL.md` for isolating untrusted code, and `../desktop-and-browser-extension-development/SKILL.md` for browser extensions.

For native Rust workspace development outside the Wasm boundary, use [rust-development-and-cargo](../rust-development-and-cargo/SKILL.md).

## Part 1 — Reading and assessment

1. Identify the reason to use Wasm, such as intensive image processing, cryptography or parsing, library reuse, portability, or plugin isolation. If JavaScript meets the requirements, document the decision and keep the simpler implementation.
2. Identify the target, such as a browser, Node, Deno, Wasmtime, Wasmer, or an edge runtime, and the interface, such as WASI, the component model, or direct JavaScript calls. Verify SIMD, threads, exceptions, and garbage collection support in the declared targets.
3. Review the host-module boundary. Account for copies between JavaScript and Wasm linear memory, serialization of complex structures, supported types, and responsibility for releasing memory. Measure whether frequent small calls outweigh the gains.
4. Review binary size, streaming compilation, caching, lazy loading, and fallback behavior when Wasm is unavailable.
5. Restrict the host capabilities exposed to the module, including file and network access, and cap memory and execution time. Validate untrusted inputs because memory errors in the source code can persist inside the module.

In **read-only mode**, deliver the assessment and plan using `Severity | Source | Evidence | Applicability/Status | Recommended action`. Leave the build untouched.

## Part 2 — Implementation and validation

1. Pin toolchain and target versions. Build the module and bindings, for example with `wasm-bindgen` or `wasm-pack` for Rust or Emscripten for C/C++. Optimize with `wasm-opt` and measure size before and after.
2. Reduce boundary crossings with contiguous buffers and batched calls. In browsers, use Web Workers to keep the UI responsive.
3. Benchmark against the JavaScript implementation with the same inputs and hardware in multiple browsers. Record variation between runs and keep Wasm only if gains justify maintenance costs.
4. Test the module independently and through the real integration, including invalid inputs, memory exhaustion, and loading failure. Keep CSP compatible using `wasm-unsafe-eval` when required, following `../browser-security-headers/SKILL.md`.
5. Document the toolchain, how to rebuild the module, and how to update the source library.

## Deliverables

Deliver the rationale, build configuration, comparative measurements, tests, security limits, and outstanding browser or runtime checks.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To resize large images in the browser, compile the Rust routine to Wasm, run it in a Worker, and transfer the buffer once. Verify that it runs faster than JavaScript and keeps package size within budget.

In a partial installation, apply the equivalent minimum checks and record any pending work.
