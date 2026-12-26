---
name: framework-plugin-development
description: "Use when building an installable plugin, module or adapter for an existing framework: host hook APIs, peer dependencies, scoped registration, boot and teardown, and tests from a separately installed consumer. Use para desenvolver ou atualizar um plugin, módulo ou adaptador instalável de um framework existente, com hooks, dependências do host, encapsulamento, inicialização, encerramento e testes do pacote em aplicativo consumidor separado."
---

# Framework plugin development

Use this skill as a plugin author against an existing public host contract. For designing extension points and a plugin manager in the host itself, use [plugin-extension-architecture](../plugin-extension-architecture/SKILL.md). For a linter-specific rule, use [custom-linter-and-static-analysis](../custom-linter-and-static-analysis/SKILL.md).

## Part 1 — Analysis and planning

1. Identify the installed host, supported versions, existing plugin APIs, recommended registration entry point and module format. Read the host documentation for those versions; do not infer an extension point from an internal function or claim support for untested versions.
2. Select the public hook, adapter or registration API and describe ordering, initialization, scope, repeated registration, request or component lifetimes, error propagation and teardown. Separate per-instance state from shared state. Decide what a second registration does: isolate, reject or intentionally share.
3. Define the options schema, defaults, invalid configurations and dependency relationships. Declare host compatibility with peer dependencies where appropriate; avoid bundling a second host copy. Specify public exports, types, capabilities and resource access. If the host cannot isolate third-party code, do not promise security isolation.
4. Plan a clean consumer test against the packed artifact, not workspace source aliases. Include a happy path, invalid configuration, sibling/clean-instance behavior, teardown, and representative tested host versions. Identify hosts or cases that the environment cannot test.

In **read-only mode**, compare the public contract, package manifest, registration path, tests and actual consumer behavior; do not modify application code.

## Part 2 — Implementation and validation

1. Use only documented public hooks unless the user explicitly accepts a private API risk. Validate options before acquiring resources, keep registration scoped, implement predictable errors, and release resources or subscriptions on shutdown, including partial startup failures.
2. Implement the smallest plugin with explicit imports/exports and generated declaration files where applicable. Keep dependencies pinned for the development fixture and test the actual distributable package files. Document package subpaths, interoperability and any unsupported module formats.
3. Build and pack the plugin, install it into a temporary consumer outside the workspace, and invoke the supported host registration API. Check behavior before and after activation. Assert negative controls, initialization failure, repeated initialization where supported, and resource disposal. Verify public exports and types in the consumer. Exercise the exact supported host-version matrix before expanding claims.
4. Run the consumer's tests through CI on relevant targets. Keep the same packed-artifact identity when testing a publication candidate. For upgrades, compare previous and current versions in isolated consumers and stop if incompatible behavior is not explicitly approved. For authorized publication, use [release-versioning-and-publishing](../release-versioning-and-publishing/SKILL.md); packing or dry-run is not permission to publish.

## Executable reference

From this skill's `scripts/` directory with Node.js 24 and npm, run `npm ci --ignore-scripts --no-audit --no-fund` then `npm test`. The private TypeScript example uses Fastify 5.12.10, compiles public declarations, packs into a temporary directory, installs that tarball into a separate consumer with locked npm ci offline (using the cache populated by npm ci), type-checks imports and executes HTTP injection tests. No registry publication or external service is needed by the consumer. The reference tests one host version; it does not establish every compatible Fastify version or general framework support.

## Delivery

Deliver the plugin contract, installation guide, packed-consumer evidence, tested compatibility matrix, limitations and upgrade or removal instructions. For a full review or audit, deliver the consolidated technical report as `.md` and `.pdf` following [project-review-router](../project-review-router/SKILL.md). In a partial installation, apply the equivalent checks and document missing skills or unsupported targets.

### Example

A Fastify plugin sets a demo response header only on its encapsulated route. Register it with a prefix, verify the header in the inner route, verify its absence in a sibling route and in an independent instance, reject an invalid label during boot and assert that the shutdown hook runs once. Pack the example and install it in a temporary consumer instead of importing the plugin source from the repository.

## Related skills

- [javascript-framework-creation](../javascript-framework-creation/SKILL.md)
- [javascript-framework-evolution](../javascript-framework-evolution/SKILL.md)
- [plugin-extension-architecture](../plugin-extension-architecture/SKILL.md)
- [typescript-strict-typing](../typescript-strict-typing/SKILL.md)
- [release-versioning-and-publishing](../release-versioning-and-publishing/SKILL.md)
