---
name: javascript-framework-creation
description: "Use when creating a new JavaScript or TypeScript framework with its own runtime, lifecycle, public contracts and first automated npm release. Use para criar um framework próprio em JavaScript ou TypeScript do zero e automatizar a primeira publicação no npm."
---

# JavaScript and TypeScript framework creation

For application-level Node runtime, streams and cancellation use [nodejs-runtime-and-streams](../nodejs-runtime-and-streams/SKILL.md).

To build a project generator with npm create and configurable templates, use [framework-scaffolding-and-project-generators](../framework-scaffolding-and-project-generators/SKILL.md).

For implementing a separately installed plugin against an existing framework, use [framework-plugin-development](../framework-plugin-development/SKILL.md).
For a language parser, lowering or code generator, use [compiler-and-transpiler-development](../compiler-and-transpiler-development/SKILL.md).

## Part 1 — Analysis and planning

1. Confirm the product is a framework controlling execution of consumer code. Identify domain, problem, audience, target (server, browser or both) and a minimal use case. For an existing framework use javascript-framework-evolution.
2. Detect language, package manager, lockfile, workspaces and CI. Define supported versions, module formats and boundaries between core, adapters and extensions. Justify separate packages and avoid mandatory dependencies for optional integrations.
3. Specify configuration, startup, hook order, failure handling, disposal and public API from a consumer example. Define internals and compatibility guarantees.
4. Check name, scope, ownership, license, visibility, registry and release policy. Name availability alone does not authorize publishing.

In **read-only mode**, write only reports. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and testing

1. Implement an end-to-end path with instance-scoped core, validated configuration, a reference adapter and safe shutdown. Test partial startup, hook failures, instance isolation and repeated disposal.
2. Configure reproducible builds, type declarations and package.json with name, version, license, repository, engines, exports, types and files. Use peerDependencies only for dependencies shared with consumers. Support import and require only when implemented and tested.
3. Create a minimal app, quickstart, API reference and compatibility policy. Test the example installed from the packaged artifact outside the workspace without local aliases. Check types, public subpaths and blocked private modules.
4. Implement the npm automation from release-versioning-and-publishing in the target project. Configure initial delivery according to account capabilities. If trusted publishing requires an existing package, document the authorized bootstrap step and test the remaining flow without publishing.
5. Simulate tag mismatch, occupied version and failing tests. Verify they prevent upload. Check a clean install in each supported environment before the first stable version.

## Delivery

Deliver code, working example, documentation, tested package, workflow and evidence. In a partial installation, implement CI with an authorized protected event, version check, tests, `npm pack`, clean install and automatic publication of the same archive via OIDC where supported. Without authorization, simulate only.
For a full review or audit, generate a technical report in both `.md` and `.pdf` following project-review-router or render locally with summary, evidence, severity, actions and limits. Verify files and report failures.

### Example

For an HTTP framework, have the core call handlers registered by the app. Install the package in an empty project and verify route response and shutdown without leaked resources.

## Related skills

- [release-versioning-and-publishing](../release-versioning-and-publishing/SKILL.md)
- [javascript-framework-evolution](../javascript-framework-evolution/SKILL.md)
- [plugin-extension-architecture](../plugin-extension-architecture/SKILL.md)
- [typescript-strict-typing](../typescript-strict-typing/SKILL.md)
- [monorepo-build-and-ci](../monorepo-build-and-ci/SKILL.md)
