---
name: release-versioning-and-publishing
description: "Use when automating software releases, publishing libraries and SDK packages to npm or other registries, checking published artifact integrity and resuming partial publication. Use ao planejar versionamento, changelogs e publicação automatizada de aplicações, bibliotecas e SDKs, conferir versões no registro e retomar publicação parcial."
---

# Release versioning and automated publishing

## Part 1 — Reading and planning

1. Read the tags, manifests, release history, CI and publishing destinations. Identify the application artifacts and the distributed packages, their consumers and the source of truth for versions.
2. Define semantic versioning where there is a public contract, stable and pre-release channels, and handling of breaking changes. In monorepos, document when packages share one version or follow independent versions.
3. Map the flow from commit to artifact and record preconditions, permissions, checks and failure recovery. Define how to tell which destinations already received a version after a partial publication.
4. Deliver the plan, examples of version increments and the acceptance criteria. For review requests, stop after the report.

## Part 2 — Implementation and testing

1. Reuse the existing workflows and tools. Prepare the version, the tag and the release notes from the same commit. Record breaking changes, migration instructions and the artifact's origin.
2. For applications, build and validate the artifacts that match the version. Publish identifiable, immutable artifacts and, when promoting between environments, reuse the validated artifact. Document how to go back to a previous version and how data changes affect that rollback.
3. For libraries and SDKs, validate the manifest, the packaged files and installation in a clean project. Check internal dependencies and publish in a compatible order. Use pre-release channels when needed and distinguish the immutable version from the channel pointer.
4. Separate the PR checks from the publishing step. Restrict credentials to the destination and the authorized context. Handle re-runs by querying the destinations and verifying the identity of the artifact already published. On a mismatch, stop and record the affected version for recovery.
5. Test version increment, notes generation, pre-release, packaging, partial failure and re-run in dry-run mode or an authorized environment. Do the external publishing only with authorization and verify versions, artifacts and channels at each destination after publishing.
6. Deliver the changes, the test evidence and the instructions to resume a release, publish a corrective version or roll back the promotion.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

## Automated npm publishing

1. In the target project, trigger CI on a protected tag or authorized release merge. Verify approved commit, exact version, name, registry, visibility and channel. Serialize per package. Run only unprivileged checks on pull requests.
2. Without publish credentials, install from the lockfile, test, build and run `npm pack --json`. Inspect the file allowlist and exclude secrets. Record integrity and test the .tgz in a clean consumer. Transfer the immutable artifact and verify its digest before publishing.
3. Configure npm Trusted Publishing for the authorized repository, workflow and environment. Check runner and CLI support for OIDC. On GitHub Actions limit `id-token: write` to the publish job with `contents: read`. Do not run project scripts in that job. Report missing configuration without exposing tokens.
4. Check `npm view "$NAME@$VERSION" dist.integrity` on the confirmed registry. For existing versions require matching integrity and check the channel. Block on network or authentication failures. On confirmed absence run `npm publish "$TGZ" --ignore-scripts --registry "$REGISTRY" --access "$ACCESS" --tag "$CHANNEL"` with validated values and provenance where supported. Append `--dry-run` for simulation.
5. Verify remote integrity, dist-tags and exact-version installation. Never reuse a version. Restore the prior channel with authorization to reverse promotion.

### Example

To publish a library, derive the semantic version from the commits, generate the changelog, publish from CI with a short-lived credential, verify the package in a clean project and have a procedure to identify and fix a partial publication in one of the registries.

## Related skills

- [javascript-framework-creation](../javascript-framework-creation/SKILL.md)
- [javascript-framework-evolution](../javascript-framework-evolution/SKILL.md)
- [release-readiness-review](../release-readiness-review/SKILL.md) for readiness criteria before publishing.
- [api-documentation-and-sdks](../api-documentation-and-sdks/SKILL.md) for generating and validating API clients.
- [python-packaging-and-pyproject](../python-packaging-and-pyproject/SKILL.md) for building and publishing Python packages from pyproject.toml.

In a partial installation, apply the equivalent minimum checks and record what is pending.
