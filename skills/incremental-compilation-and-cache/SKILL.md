---
name: incremental-compilation-and-cache
description: "Use when implementing incremental compilation, module dependency graphs, artifact caching and selective invalidation. Use para implementar compilação incremental por módulo, cache de artefatos e recompilação seletiva de dependências."
---

# Incremental compilation and artifact caching

## Part 1 — Analysis and planning

1. Identify compilation units, generated inputs, dependency discovery, compiler version, flags, target, runtime and observable outputs. Record the clean build as the reference.
2. Model imports and reverse dependencies. Detect missing modules and cycles before scheduling. Reject unsupported cycles or compile strongly connected groups together.
3. Specify fingerprints for source, tools, options and exported interfaces. Include inline bodies, macros and constants when consumers depend on them. Normalize only proven irrelevant changes. Preserve location-sensitive diagnostics and source maps separately.
4. Set cache ownership, retention, concurrency and recovery rules. Measure clean, unchanged and edited builds on representative projects.

In **read-only mode**, preserve sources, artifacts and caches and write only reports. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and tests

1. Capture a consistent input snapshot. Compute stable keys using ordered serialization. Invalidate deleted or renamed units and changed dependencies. Stop propagation only when the consumer-visible contract is unchanged.
2. Schedule ready units with bounded parallelism. Wait for successful prerequisites before consuming outputs. Keep artifact ordering deterministic.
3. Validate cached artifacts before reuse. Rebuild damaged entries and publish atomically after success. Coordinate writers, isolate trust domains and never deserialize executable cache payloads.
4. Compare full and incremental artifacts and behavior after edits, reversions, tool upgrades, dependency changes, corruption and failures. Check that a failed build preserves the previous cache.
5. Report hits, misses, rebuilt units, wall time and storage. Benchmark under equal worker counts and include cache I/O. Avoid machine-specific CI speed thresholds.

## Executable reference

Keep the sibling compiler installed. From `scripts/` with Python 3.10+ run `python3 -B incremental.py example.json .demo-cache` twice. Add `--clean` to bypass reuse or `--workers 1` for serial builds. Run `python3 -B test_incremental.py` and `python3 -B benchmark.py`.
Each JSON key names an integer expression module. Its exported value is its entire interface. The example lexes all sources and stores position-free stack instructions with resolved imports. Threads process independent modules in batches.
Use a dedicated trusted directory with one writer. Checksums detect accidental damage. The demo rewrites one manifest on changes and does not authenticate shared cache entries.

## Delivery

Deliver the dependency graph, key rules, cache implementation, comparison tests, measurements and limits. For a full review or audit generate technical reports in `.md` and `.pdf` following project-review-router. In a partial installation, install the sibling compiler or adapt its lexer and compilation interface. Render Markdown to PDF with summary, evidence, severity, actions and limits.

### Example

Change price from 10 to 11 in a copy of example.json. Expect only price, subtotal and total to rebuild and total to become 46. Compare with a clean build.

## Related skills

- [compiler-and-transpiler-development](../compiler-and-transpiler-development/SKILL.md)
- [monorepo-build-and-ci](../monorepo-build-and-ci/SKILL.md)
- [language-server-development](../language-server-development/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
- [package-manager-development](../package-manager-development/SKILL.md)
