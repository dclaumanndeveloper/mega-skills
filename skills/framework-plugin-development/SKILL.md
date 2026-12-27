---
name: framework-plugin-development
description: "Use when authoring an installable framework plugin against an existing host API, testing package compatibility and automating npm releases. Use para desenvolver plugins distribuíveis para frameworks existentes, testar integração e automatizar publicação no npm."
---

# Framework plugin development

## Part 1 — Analysis and planning

1. Detect framework, resolved version, runtime and package manager from the manifest, lockfile and consumer app. If the core lacks an extension contract, route its design to plugin-extension-architecture.
2. Inspect public extension points and select a supported hook, middleware or interceptor. Map order, scope, isolation across instances, error handling and shutdown.
3. Define a framework, plugin and runtime version matrix. Check module formats, types and shared dependencies. Minimize permissions, data access and external integrations.
4. Plan configuration, registration, upgrades and removal around an observable consumer behavior. Identify effects requiring cleanup.

In **read-only mode**, preserve the project and write only reports. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and testing

1. Create a standalone package with a public entry, TypeScript declarations and explicit distribution files. On npm declare the shared framework in peerDependencies and avoid bundling another core copy.
2. Validate options before installing hooks. Isolate state per instance and handle duplicate registration. Automate registration through official mechanisms where available or expose an explicit integration function. Avoid global mutations on import.
3. Implement functionality and release resources on failure and shutdown. Document when disabling requires restart. Test invalid settings, collisions, order, isolation and coexistence with other plugins.
4. Run npm pack and install the archive in a clean app. Verify types, startup and actual effects. Test minimum and recent supported versions in CI and record unverified combinations.
5. Simulate upgrades and rollback to the previous package and configuration. Remove registration and dependency and verify the app works without plugin effects.
6. Implement SemVer, changelog and automated publishing following release-versioning-and-publishing. Require an authorized destination and passing tests. Validate the published package in a clean consumer.

## Executable reference

With Bash, Node.js 24 and npm, run `bash scripts/verify.sh` from this skill folder. The private example installs a Fastify 5 plugin into a temporary TypeScript app, tests /api/status and cache header scope and removes the package.

## Delivery

Deliver package, consumer app, documentation, tested matrix, workflow and rollback instructions. In a partial installation, configure CI with a protected event, clean install, tests and authorized publication of the same artifact via OIDC where supported. Without authorization, simulate only.
For a full review or audit, generate a technical report in both `.md` and `.pdf` following project-review-router or render locally with summary, evidence, severity, actions and limits. Verify files and report failures.

### Example

Register the status plugin under two prefixes and verify each response identifies the correct service without changing other routes.

## Related skills

- [plugin-extension-architecture](../plugin-extension-architecture/SKILL.md)
- [javascript-framework-creation](../javascript-framework-creation/SKILL.md)
- [javascript-framework-evolution](../javascript-framework-evolution/SKILL.md)
- [release-versioning-and-publishing](../release-versioning-and-publishing/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
