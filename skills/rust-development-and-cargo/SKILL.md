---
name: rust-development-and-cargo
description: "Use when building, reviewing or fixing Rust libraries and native programs: Cargo crates and workspaces, ownership, borrowing, lifetimes, structured errors, async Rust, unsafe code, cross-platform compilation, features, and testing. Use para desenvolver, revisar ou corrigir bibliotecas e programas Rust nativos: crates e workspaces Cargo, ownership, empréstimos, lifetimes, erros, Rust assíncrono, código unsafe, compilação multiplataforma, features e testes."
---

# Rust development and Cargo

Use this skill for the Rust language, native crates and Cargo-based projects. For compiling to Wasm and host interoperability, use [webassembly-development-and-integration](../webassembly-development-and-integration/SKILL.md). For Tauri or Electron UI, IPC and installers, use [desktop-and-browser-extension-development](../desktop-and-browser-extension-development/SKILL.md). For general process pools and workload orchestration, use [parallel-processing-and-worker-pools](../parallel-processing-and-worker-pools/SKILL.md).

## Part 1 — Analysis and planning

1. Identify the workspace root, member crates, targets (library, CLI, service or native bindings), Cargo resolver, edition, rust-version (MSRV), rust-toolchain configuration, Cargo.lock policy and supported platforms. Inspect cargo metadata and the dependency feature graph. Distinguish the compiler used by CI from the minimum supported compiler; check both against the declared dependency graph.
2. Reproduce the failing command or baseline test with the declared toolchain. Use locked resolution when the project has a committed lockfile; do not delete it or update dependencies as a workaround. Separate compiler errors, linker failures, build.rs or native library problems, and actual test failures. For a review, remain read-only and write findings using `Severity | Origin | Evidence | Applicability/Status | Recommended action`.
3. Map ownership and data lifetime to each interface: prefer borrowed parameters when the caller keeps ownership, owned values when data escapes the caller, and shared ownership only when needed. Identify cancellation and drop behavior at asynchronous boundaries, thread ownership, and where serialization or FFI changes resource responsibility.
4. Define failure contracts: input errors, I/O errors, retryable failures, invariant violations and panic behavior. Specify numeric overflow and encoding behavior. Identify optional features and native target dependencies before claiming a platform or feature is supported.

## Part 2 — Implementation and validation

1. Resolve compiler errors by tightening lifetimes, moving ownership deliberately, or narrowing borrow scopes. Avoid blanket clone, unnecessary static lifetimes, and Arc/Mutex introduced solely to silence the compiler. Use enums and newtypes to express valid states. Avoid exposing needless lifetime or implementation details in a public API.
2. Return typed Result errors from fallible library boundaries; implement Display and Error, preserve source errors where applicable, use checked arithmetic for critical bounds, and convert errors to meaningful exit codes or responses in the app. Do not unwrap external input or mask the original error. Test expected negative paths without relying on panics.
3. For async Rust, verify the runtime, cancellation mechanism, Send/Sync requirements, and blocking boundaries. Do not hold a blocking mutex across await. Track spawned tasks, propagate deadlines, bound queues, and define the disposition of partial side effects when futures are dropped. Test cancellation during work and shutdown; a timeout alone does not guarantee that spawned or blocking work stopped.
4. Prefer safe APIs. Where unsafe is unavoidable, document the safety contract, pointer validity and alignment, initialization, ownership, aliasing, threading and panic/unwind rules at the boundary. Keep the unsafe region narrow and enforce prerequisites in the safe wrapper. Review unsafe dependencies and build scripts; use Miri or sanitizers only where targets and tools support them and do not treat their success as proof of soundness.
5. Keep package features additive where possible, optional dependencies genuinely optional, and default features intentional. Verify supported combinations separately rather than assuming all-features represents every consumer. Check Cargo.lock, MSRV and public API changes together. For distribution beyond the workspace, use [release-versioning-and-publishing](../release-versioning-and-publishing/SKILL.md); validate packaging without publication unless authorized.
6. Run formatting, Clippy, build, tests and the real executable or consuming integration. For a committed lockfile, start with `cargo fmt --all -- --check`, `cargo clippy --workspace --all-targets --locked -- -D warnings`, and `cargo test --workspace --locked`. Add feature and target matrices where declared. Run the minimum toolchain and the supported current toolchain; run OS-specific behavior on native Linux and Windows jobs, not merely a successful cross-compilation. Report exact versions, flags, targets, tests, and skipped checks.

## Executable reference

From this skill's scripts directory, a dependency-free Cargo workspace with Rust 1.85 minimum contains the checked-sum library and a CLI. Run `cargo fmt --all -- --check`, `cargo clippy --workspace --all-targets --locked -- -D warnings` and `cargo test --workspace --locked`. Run `cargo run --locked -p checked-sum-cli -- 2 -3 10` and verify 9 on stdout. A malformed integer, empty arguments, or overflow yields exit 2 and no partial stdout. Tests cover signed limits, stepwise overflow, and non-Unicode arguments on Unix. Nothing is published. The fixture does not cover async, FFI or GUI behavior.

## Delivery

Deliver the code, reproducible Cargo commands, toolchain and feature matrix, test results, remaining warnings and limits; distinguish actual runtime tests from a successful compile. For a full review or audit, generate both `.md` and `.pdf` following project-review-router; in a partial installation, render Markdown locally with summary, evidence, severity, actions and limits. Verify both outputs and identify any failure.

### Example

A Rust CLI receives several signed 64-bit integer arguments. Keep parsing and checked addition in a reusable library returning structured errors; let the binary handle OS argument conversion, stderr and exit codes. Exercise the compiled binary with valid and invalid input, test overflow in the library, and test the same locked workspace on the declared minimum toolchain and both Linux and Windows. Do not call a cross-compiled binary a Windows runtime test.

## Related skills

- [native-language-bindings-and-ffi](../native-language-bindings-and-ffi/SKILL.md) for native ABI boundaries between languages.

- [application-error-handling](../application-error-handling/SKILL.md)
- [concurrency-and-race-condition-diagnosis](../concurrency-and-race-condition-diagnosis/SKILL.md)
- [reproducible-development-environments](../reproducible-development-environments/SKILL.md)
- [release-versioning-and-publishing](../release-versioning-and-publishing/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record pending work.
