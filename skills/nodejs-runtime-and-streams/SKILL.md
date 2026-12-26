---
name: nodejs-runtime-and-streams
description: "Use when developing or debugging Node.js runtime code: event loop, promises, AbortController and AbortSignal, Node streams and pipeline, backpressure, incremental file processing, resource cleanup, graceful shutdown, open handles and memory leaks. Use para desenvolver ou diagnosticar código no runtime Node.js: event loop, promises, AbortController e AbortSignal, streams Node e pipeline, backpressure, processamento incremental de arquivos, liberação de recursos, encerramento seguro, handles abertos e vazamentos de memória."
---

# Node.js runtime and streams

Use this skill for Node-specific runtime behavior in applications and libraries. For compile-time TypeScript contracts use [typescript-strict-typing](../typescript-strict-typing/SKILL.md); for authoring frameworks use [javascript-framework-creation](../javascript-framework-creation/SKILL.md); for WebSocket or SSE protocol design use [realtime-updates-and-streaming](../realtime-updates-and-streaming/SKILL.md).

## Part 1 — Reading and planning

1. Identify actual Node version, supported runtime matrix, package/module mode (ESM or CommonJS), entry points and test runner. Reproduce with the same runtime; distinguish import/build problems from asynchronous runtime errors. Inspect runtime APIs against the minimum supported version rather than extrapolating from the local Node installation.
2. Map event-loop work, I/O, timers, CPU-heavy callbacks and native/library thread-pool work. Locate synchronous filesystem calls, long JSON parsing, unbounded Promise.all, floating promises and callbacks that never settle. Identify the owner of each socket, stream, timer, listener and worker.
3. For streams, identify byte versus object mode, chunk boundaries, encoding, upstream and downstream speeds, buffer sizes, destination ownership and error propagation. Define cancellation, deadline, partial-output and commit semantics before implementing a pipeline. Neither highWaterMark nor a stream alone guarantees a fixed total memory cap.
4. For review requests remain **read-only** and record `Severity | Origin | Evidence | Applicability/Status | Recommended action`. State which paths were reproduced and the runtime/resource limits.

## Part 2 — Implementation and validation

1. Prefer awaitable APIs and ensure rejected work is caught by its owner. Bound concurrent and admitted work; use asynchronous I/O, move measured CPU-heavy work to an appropriate bounded worker pool, and avoid relying on worker threads for ordinary I/O. Use [parallel-processing-and-worker-pools](../parallel-processing-and-worker-pools/SKILL.md) for CPU parallelism.
2. Use `node:stream/promises` pipeline for finite pipelines whose streams the operation owns; let it propagate backpressure, errors and teardown. If writing manually, wait for drain when write returns false, handle sink close/errors and never accumulate unbounded pending chunks. Set object-mode and byte-mode thresholds appropriately; avoid concatenating whole large inputs or assuming each chunk is a complete character or record. Use incremental decoders/framing and cap record and expansion sizes for untrusted inputs.
3. Propagate AbortSignal from the caller through compatible I/O and pipeline APIs; check already-aborted signals and remove custom listeners/timers. Compose deadlines and cancellation where supported. Destroy owned streams and await their completion; do not assume abort stops unrelated work or undoes a committed external effect. Avoid reusing failed streams and avoid destroying shared resources without ownership.
4. For file outputs, stage in a private directory on the destination filesystem, verify successful close and report the publication boundary. Choose explicit replace or no-replace semantics, preserve existing destinations on failures, await cleanup, distinguish cleanup failure after commit from no commit, and account for filesystem capability and crash recovery. Do not confuse rename/link visibility with durable persistence.
5. On service shutdown stop admission, drain within a documented budget, abort remaining owned work as appropriate, close server, database pools, timers, file handles and workers, and report incomplete cleanup. Do not use process.exit to hide leaks. Distinguish heap, RSS, external buffers and event-loop delay; collect profiles and resource evidence before changing concurrency or memory limits. Use [application-profiling](../application-profiling/SKILL.md) for deeper investigation.
6. Test actual pipeline output with independent decoding/hash, slow or failing stages where relevant, cancellation before and during work, cleanup, repeated or simultaneous operations and predictable failure status. Test supported Node versions and native OS combinations; measure memory and throughput for representative loads before claiming limits. For network overload use [rate-limiting-and-backpressure](../rate-limiting-and-backpressure/SKILL.md).

## Executable reference

From this skill's scripts directory run `node --test gzip-file.test.mjs` using Node 22 or 24. The dependency-free ESM fixture exposes gzipFile and gzipFrom; stream a file through gzip to a private staging file and publish using a no-replace hard link. The tests compress and stream-decode a 16 MiB binary file with matching SHA-256; exercise missing/failed sources, cancellation before and during execution, existing destination and same-path preservation, simultaneous publication, and directory cleanup. The filesystem must support hard links (the Linux/Windows CI matrix checks native runners); unsupported filesystems fail rather than overwrite. No network, package publication, production resource policy, hard memory bound or crash durability is claimed.

## Delivery

Deliver runtime/source changes, ownership and failure contracts, supported versions and platforms, reproducible test and benchmark commands, results and limits. For a full review or audit, deliver both `.md` and `.pdf` following [project-review-router](../project-review-router/SKILL.md). Verify both files and report any failures.

### Example

A Node service needs to gzip an upload too large to buffer. Pipe a read stream through gzip into a temporary destination using pipeline and an AbortSignal. Publish only on success without overwriting an existing file. Verify decoded bytes against the original hash, cancel a live pipeline and check that its streams close and temporary files disappear. Race two writers to the same output and ensure only one succeeds.

## Related skills

- [typescript-strict-typing](../typescript-strict-typing/SKILL.md)
- [javascript-framework-creation](../javascript-framework-creation/SKILL.md)
- [realtime-updates-and-streaming](../realtime-updates-and-streaming/SKILL.md)
- [parallel-processing-and-worker-pools](../parallel-processing-and-worker-pools/SKILL.md)
- [rate-limiting-and-backpressure](../rate-limiting-and-backpressure/SKILL.md)
- [application-profiling](../application-profiling/SKILL.md)

In a partial installation, apply equivalent minimum checks, render review Markdown locally with summary, evidence, severity, actions and limits, and record pending work.
