---
name: javascript-framework-evolution
description: "Use when maintaining an existing JavaScript or TypeScript framework as its author, evolving runtime contracts, migrating consumers and automating npm upgrades. Use para atualizar um framework próprio já publicado, validar compatibilidade e automatizar novas versões no npm."
---

# JavaScript and TypeScript framework evolution

## Part 1 — Analysis and planning

1. Confirm package, maintainer and requested change. For a dependency bump in a consuming app alone, use dependency-update-automation. Detect workspaces, version tooling and existing automation.
2. Identify the baseline from the npm channel and confirm name, registry, exact version, integrity and corresponding commit. If offline, use a supplied trusted artifact and document comparison limits.
3. Inventory exports, types, defaults, hooks, errors, extensions, runtimes and supported peer versions. Select representative apps and capture baseline behavior.
4. Classify impact using SemVer policy and the consumer contract. Include dropped support, behavior changes and narrowed types. Plan deprecation, transition and recovery to a stable version.

In **read-only mode**, write only reports. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and testing

1. Reproduce the issue or pin expected behavior in tests. Change affected core and adapters. Preserve promised compatibility and provide deprecation warnings with alternatives and timelines.
2. Pack the candidate and install baseline and candidate in separate clean projects. Run identical build, type, startup, extension, shutdown and performance tests. Block unexpected regressions and document intentional differences.
3. For breaking changes, test migration of a legacy app with before and after examples. For automated transformations provide a dry run, preserve local edits and test that a second run introduces no further changes.
4. Update versions, internal dependency ranges, lockfile, changelog and migration guide. Implement or adjust the npm workflow from release-versioning-and-publishing without introducing competing publishers.
5. For risky changes, publish an authorized prerelease to next, install the exact version in consumers and verify latest stayed untouched. Retest the stable artifact under its own version. Promote only after approved criteria pass.
6. Simulate partial failure and reruns. Record each channel's previous version. For incidents prepare a fresh corrective version and authorized channel rollback. Advise pinned consumers to update explicitly.

## Delivery

Deliver changes, before/after matrix, API differences, migration, workflow, evidence and recovery steps. In a partial installation, configure CI with an authorized protected event, version check, tests, `npm pack`, clean install and automatic publication of the same archive via OIDC where supported. Without authorization, simulate only.
For a full review or audit, generate a technical report in both `.md` and `.pdf` following project-review-router or render locally with summary, evidence, severity, actions and limits. Verify files and report failures.

### Example

When replacing a public hook, test a legacy extension during deprecation and a migrated one on the next major version. Block promotion if the migrated extension fails.

## Related skills

- [release-versioning-and-publishing](../release-versioning-and-publishing/SKILL.md)
- [javascript-framework-creation](../javascript-framework-creation/SKILL.md)
- [dependency-update-automation](../dependency-update-automation/SKILL.md)
- [differential-testing-and-migration-validation](../differential-testing-and-migration-validation/SKILL.md)
