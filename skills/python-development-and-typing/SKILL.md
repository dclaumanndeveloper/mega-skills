---
name: python-development-and-typing
description: "Use when developing, reviewing or refactoring Python application code: type annotations, mypy or Pyright, Protocol and TypedDict, dataclasses, runtime validation, asyncio tasks and cancellation, context managers, Ruff, pytest and Python version compatibility. Use para desenvolver, revisar ou refatorar código Python: anotações de tipos, mypy ou Pyright, Protocol e TypedDict, dataclasses, validação em execução, tarefas asyncio e cancelamento, context managers, Ruff, pytest e compatibilidade entre versões."
---

# Python development and typing

Use this skill for Python language-specific application and library development. For metadata, dependency resolution, wheels and publication use [python-packaging-and-pyproject](../python-packaging-and-pyproject/SKILL.md); for CPU-bound work distribution use [parallel-processing-and-worker-pools](../parallel-processing-and-worker-pools/SKILL.md); for Qt UI and event-loop integration use [native-desktop-application-development](../native-desktop-application-development/SKILL.md).

## Part 1 — Reading and planning

1. Identify supported Python implementations and versions, interpreter/environment paths, package boundaries, runtime dependencies, Ruff/linter settings, type checker and pytest configuration. Run existing tests and selected checks before editing; distinguish failing tests, static diagnostics and environment/import errors. Preserve the project's chosen tools unless a change is justified.
2. Map untyped boundaries (JSON, environment, CLI, plugins, database and third-party SDKs) and runtime contracts. Identify where optional values, mutable defaults, untyped decorators, missing stubs or circular imports cause uncertainty. Distinguish absence from an explicit null and static typing from runtime validation.
3. Map synchronous and asynchronous ownership: who creates the event loop, starts and awaits tasks, owns resources, sets deadlines and handles shutdown. Locate blocking I/O and CPU work on the loop, unbounded submissions, detached tasks and suppressed cancellations.
4. Decide which versions and platforms to test, strictness scope and acceptance criteria. For legacy code, add typed boundaries incrementally rather than hiding diagnostics globally. In **read-only mode**, deliver findings as `Severity | Origin | Evidence | Applicability/Status | Recommended action` without changing the project.

## Part 2 — Implementation and validation

1. Express contracts with precise return types, unions, modern collections, dataclasses, Protocol, TypedDict or generic types where useful. Prefer read-only interfaces for inputs not mutated. Narrow unknown data through explicit validation and typed conversion; annotations, casts and TypedDict do not validate runtime payloads. Avoid pervasive Any, unjustified casts, blanket ignores, mutable defaults and newer syntax unsupported by the minimum interpreter.
2. Enforce mypy or Pyright at typed boundaries and expand strict checking as practical. Inspect library stubs and missing imports rather than disabling discovery for entire namespaces. Explain narrowly scoped suppressions; run Ruff (or the project's equivalent) for lint and consistent formatting, not as a substitute for type or runtime tests.
3. Model expected exceptions explicitly and preserve causes with exception chaining. Use context managers or try/finally for files, connections and locks, and async context managers for async resources. Keep exception handlers narrow; do not swallow CancelledError or fall back silently on unexpected failures.
4. Use structured concurrency (TaskGroup on Python 3.11+ or the framework's equivalent) for related work. Decide fail-fast versus partial-success semantics and handle ExceptionGroup deliberately. Bound admitted work and concurrent operations, apply deadlines including waiting time, await completed cancellation and cleanup, and preserve caller cancellation. A timeout is cooperative, not a guarantee that blocking threads or subprocesses stopped. Avoid asyncio.run inside an existing loop; use the owning runtime's integration.
5. Keep blocking I/O off the event loop using appropriate async libraries or managed threads; measure CPU workloads and use bounded workers where appropriate. Do not hold blocking locks across await; route race and deadlock diagnosis to [concurrency-and-race-condition-diagnosis](../concurrency-and-race-condition-diagnosis/SKILL.md).
6. Run static checks on production and test code; add tests for validated input, normal and negative paths, resource release on success/failure, timeout, cancellation and sibling termination. Prefer events and observable invariants over timing sleeps. Use isolated fakes for external I/O, and run real integrations when claimed. Verify the minimum and other supported versions in native CI and keep dependency resolution reproducible. Report skipped combinations and coverage separately from type checking.

## Executable reference

In this skill's scripts directory, create a fresh Python 3.11 or 3.12 environment. Install dev tools with `python -m pip install --require-hashes --only-binary=:all: -r requirements-dev.txt`, then `python -m ruff check .`, `python -m ruff format --check .`, `python -m mypy` and `python -m pytest`. The finite-batch service uses a typed async dependency, validated external keys, ordered results, TaskGroup, a concurrency cap and a cooperative batch deadline. The suite checks failure and caller cancellation cleanup, timeout, malformed input, admission bounds and an incompatible consumer rejected by mypy. Runtime code uses only the standard library; CI tests Linux and Windows. This example is not a web framework, unbounded queue or CPU worker implementation.

## Delivery

Deliver the source, type and lint configuration, reproducible commands, behavior and compatibility matrix, test outcomes and remaining risks. For a full review or audit, deliver both `.md` and `.pdf` following [project-review-router](../project-review-router/SKILL.md). Verify both outputs and report any failures.

### Example

A Python background service fetches three values asynchronously. Give its dependency a typed callable interface and validate external keys before scheduling. If one fetch fails, cancel and await siblings instead of returning partial results. Assert that their cleanup runs, the caller's cancellation propagates, the limit is respected and a callable returning the wrong type fails static checking.

## Related skills

- [python-packaging-and-pyproject](../python-packaging-and-pyproject/SKILL.md)
- [parallel-processing-and-worker-pools](../parallel-processing-and-worker-pools/SKILL.md)
- [concurrency-and-race-condition-diagnosis](../concurrency-and-race-condition-diagnosis/SKILL.md)
- [application-error-handling](../application-error-handling/SKILL.md)
- [native-desktop-application-development](../native-desktop-application-development/SKILL.md)
- [property-based-testing](../property-based-testing/SKILL.md)

In a partial installation, apply equivalent minimum checks, render the review Markdown locally with summary, evidence, severity, actions and limits, and record pending work.
