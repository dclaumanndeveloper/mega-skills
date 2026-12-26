---
name: native-language-bindings-and-ffi
description: "Use when exposing or consuming native libraries across language runtimes with foreign function interfaces (FFI): C ABI, Rust bindings, Python ctypes or PyO3, Node-API addons, .NET P/Invoke, calling conventions, memory ownership, error translation and native binary compatibility. Use para expor ou consumir bibliotecas nativas entre linguagens com FFI: ABI C, bindings Rust, Python ctypes ou PyO3, addons Node-API, .NET P/Invoke, convenções de chamada, propriedade de memória, tradução de erros e compatibilidade binária."
---

# Native language bindings and FFI

Use this skill for an in-process native boundary between languages. For ordinary Rust crate development use [rust-development-and-cargo](../rust-development-and-cargo/SKILL.md); for Wasm use [webassembly-development-and-integration](../webassembly-development-and-integration/SKILL.md). For desktop IPC or framework plugins, use their respective skills: an IPC or plugin contract alone is not a native ABI.

## Part 1 — Reading and planning

1. Identify the producer, consumer runtimes, supported OS/architectures, toolchains, calling convention, ABI version, link mode and distribution artifact. Reproduce from a built binary in the actual consumer. Separate compile, link, library load, missing symbol, wrong architecture and runtime failures.
2. Choose the narrowest integration. Use a C ABI for simple cross-language calls; Python ctypes/cffi for an existing C interface or PyO3 for Python-native objects; Node-API for a Node native addon; .NET P/Invoke for a C interface with explicit marshalling. Prefer IPC for untrusted or crash-prone native code requiring process isolation. Confirm each supported runtime's official ABI and toolchain requirements rather than assuming source compatibility means binary compatibility.
3. Write the boundary contract before implementation: fixed-width scalar types, layout/alignment, encoding, lengths, nullability, ownership, valid lifetimes, allocator, thread affinity, callbacks and failure codes. Avoid exporting Rust-specific layout, C++ STL or language-managed objects directly through a C ABI. Use opaque handles or caller-owned buffers; define destruction in the allocator's own library.
4. Identify runtime-specific constraints: Python interpreter attachment and GIL/free-threaded behavior, Node environment and worker lifetimes, .NET pinning and delegate lifetime, and shutdown with callbacks in flight. Decide whether work can block the host event loop or requires an explicit worker.

In **read-only mode**, leave source, builds and publication state unchanged; report severity, origin, evidence, applicability/status and recommended action.

## Part 2 — Implementation and validation

1. Export deliberate, versioned symbols with explicit calling convention and documented headers or binding declarations. Validate ABI version before invoking incompatible symbols. Use C-compatible layouts when required and compare size, alignment and integer widths with the actual consumer. Do not assume platform C long or bool matches a language type.
2. Keep unsafe operations narrow. Validate lengths and numeric bounds before conversion; a null check cannot prove non-null pointer validity. Define who owns and frees each allocation, avoid crossing allocators, keep borrowed pointers valid only for the agreed period, and prevent double frees and use-after-free. Keep callbacks registered until native work drains; never call the host on arbitrary threads without its runtime's supported mechanism.
3. Translate native errors to stable status codes and host exceptions/results. Prevent panics or exceptions crossing an incompatible ABI (catch and translate when supported or document abort policy). Preserve output on failure if promised. Never silently truncate host integers, return references to temporary storage or let opaque handles escape their valid lifetime.
4. Build and inspect export names, binary architecture, library dependencies and loader paths. Load a known, trusted artifact rather than relying on the current directory or ambient search paths. For packages document platform/architecture, runtime ABI, libc or OS minimum and dependent libraries. Test installed wheels, addons or packages in clean consumers when distributing; use [python-packaging-and-pyproject](../python-packaging-and-pyproject/SKILL.md) and [release-versioning-and-publishing](../release-versioning-and-publishing/SKILL.md) as applicable.
5. Run library tests and real host calls against the same build. Cover bounds, Unicode/embedded NUL where relevant, error translation, missing or incompatible binaries, repeated calls, lifetime and shutdown; validate safe negative inputs without dereferencing fabricated invalid pointers. Add sanitizers or leak checks where supported. Test the previous ABI against the new library if backward compatibility is promised.
6. Run supported OS/architecture/runtime combinations natively; a cross-build does not prove runtime compatibility. Record unsupported combinations and separate simulated failure tests from executed native tests. Do not publish without authorization.

## Executable reference

From this skill's scripts directory with Rust 1.85.0 and Python 3.12, run `cargo +1.85.0 build --locked --offline` and `python -B test_binding.py` (use python3 if needed). The dependency-free Rust cdylib exposes ABI version 1 and checked i64 addition with a caller-owned output pointer. Python ctypes declares exact signatures, validates integer ranges and converts overflow status into an exception. The suite loads the real binary, exercises valid and invalid input, null output and unchanged output on overflow, plus a simulated ABI mismatch. The C header has a Linux smoke consumer: `cc -std=c11 -Wall -Wextra -Werror test_header.c -Ltarget/debug -lchecked_ffi -o target/test_header`, then `LD_LIBRARY_PATH=target/debug target/test_header`. CI runs the Python consumer on Linux and Windows. This fixture does not claim PyO3, Node-API, P/Invoke, callbacks, native allocation or wheel compatibility.

## Delivery

Deliver the ABI/API contract, ownership and failure rules, build and loader commands, native consumer test results, supported matrix, migration and distribution limits. For a full review or audit, deliver both `.md` and `.pdf` following [project-review-router](../project-review-router/SKILL.md). Verify both outputs and report any failures.

### Example

Expose an existing Rust calculation to Python without starting a separate process. Compile a cdylib with an ABI version symbol, declare exact integer widths in a C header and ctypes, and reject out-of-range Python values before entering native code. Check that addition overflow returns a status and does not change caller-owned output. Test the built library on each supported OS and reject a mismatched ABI before calling the computation.

## Related skills

- [rust-development-and-cargo](../rust-development-and-cargo/SKILL.md)
- [python-packaging-and-pyproject](../python-packaging-and-pyproject/SKILL.md)
- [webassembly-development-and-integration](../webassembly-development-and-integration/SKILL.md)
- [desktop-and-browser-extension-development](../desktop-and-browser-extension-development/SKILL.md)
- [application-error-handling](../application-error-handling/SKILL.md)
- [release-versioning-and-publishing](../release-versioning-and-publishing/SKILL.md)

In a partial installation, apply equivalent minimum checks, render the review Markdown locally with summary, evidence, severity, actions and limits, and record missing targets or tools.
