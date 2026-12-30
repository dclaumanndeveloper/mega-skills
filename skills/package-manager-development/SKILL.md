---
name: package-manager-development
description: "Use when building a package manager with dependency resolution, registry clients, lockfiles and offline installation. Use para desenvolver gerenciadores de pacotes com resolução de versões, dependências transitivas, registros e instalação offline."
---

# Package manager development

## Part 1 — Analysis and planning

1. Identify package boundaries, runtime, compiler, CLI consumers, registry protocols and trust domains. Separate direct intent from exact resolved state.
2. Specify manifest schema, version rules, prereleases, platform filters, duplicate versions, optional dependencies and cycle policy. Define deterministic ordering and conflict diagnostics.
3. Design immutable package identities, registry ownership by namespace, authentication, lockfile format, integrity checks and cache retention.
4. Define install, frozen restore, update, removal and offline behavior. Plan concurrency, rollback and tests on empty workspaces.

In **read-only mode**, preserve manifests, lockfiles and caches and write only reports. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and tests

1. Validate manifests and resolve constraints transitively. Backtrack on conflicts, bound the search and report incompatible requirements. Preserve locked versions during restore.
2. Use authenticated HTTPS for private sources. Scope credentials to trusted origins, reject redirects and keep secrets out of logs. Never silently fall back to public sources for private names.
3. Verify package bytes against trusted metadata and locked digests. Use content-addressed storage and reject unsafe archive paths. Disable lifecycle scripts unless explicitly required and isolated.
4. Stage installation, compile in dependency order and publish the lock atomically after success. Remove unreachable packages from active state while retaining shared dependencies.
5. Test deterministic resolution, conflicting ranges, cycles, updates, corrupt downloads, cold and offline installs, removal and recovery. Compare installed outputs and rebuild sets.

## Executable reference

Keep the sibling compiler and incremental compilation skills installed. In `scripts/` with Python 3.10+ run `python3 -B test_manager.py`. Use `python3 -B manager.py` followed by `add answer@^1.0.0`, `install --offline`, `update` or `remove answer` in that order.
The single-writer demo stores direct roots and resolved packages in .mega/mega.lock.json. Add and update resolve the whole graph. Install restores it. Removal keeps cached bytes. Only stable X.Y.Z and caret ranges are supported, with one version per name.
Use registry.json as the format for a local file or a trusted HTTPS URL supplied via --registry. Add --private only for a trusted URL and provide MEGA_REGISTRY_TOKEN via the environment. Initial hashes rely on registry trust. The demo compiles integer expressions, never package scripts.

## Delivery

Deliver CLI commands, registry and lock schemas, resolver rules, installation evidence and limits. For a full review or audit generate technical reports in `.md` and `.pdf` following project-review-router. In a partial installation, install both dependencies or adapt the build interface. Render Markdown to PDF with summary, evidence, severity, actions and limits.

### Example

Install answer and confirm base 1.1.0 produces 42. Restore offline and check that no modules rebuild. Try adding base@2.0.0 and confirm the previous lock survives.

## Related skills

- [incremental-compilation-and-cache](../incremental-compilation-and-cache/SKILL.md)
- [compiler-and-transpiler-development](../compiler-and-transpiler-development/SKILL.md)
- [dependency-update-automation](../dependency-update-automation/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
- [package-registry-development](../package-registry-development/SKILL.md)
- [toolchain-and-version-manager-development](../toolchain-and-version-manager-development/SKILL.md)
