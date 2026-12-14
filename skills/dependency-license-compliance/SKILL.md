---
name: dependency-license-compliance
description: "Use when auditing dependency licenses, generating third-party notices, or enforcing approved distribution policies in CI and releases. Use ao auditar licenças e automatizar verificações de distribuição."
---

# Dependency licensing and distribution compliance

## Part 1 — Review and planning

1. Read manifests, lockfiles, SBOMs, and final artifacts. Inventory direct, transitive, bundled, and image components, including distributed third-party assets. Record versions, sources, introduction paths, and affected artifacts.
2. Compare package metadata with license texts and notices for the exact version in use. Normalize SPDX identifiers and expressions while preserving alternatives, combinations, and exceptions. Record evidence and flag missing, custom, or conflicting licenses for review.
3. Identify distribution channels and consult approved project policy. Document notices, license texts, and other confirmed obligations per artifact. Refer interpretation questions and conflicts to legal counsel. If policy is missing, document the gap and obtain a decision before enforcing blocks.
4. Deliver a report by component and version with evidence, applicability, status, and recommended action. For audits, finish with the report.

## Part 2 — Implementation and tests

1. Reuse the adopted inventory or SBOM and analysis tooling. Version approved rules for allowed, blocked, and review-pending licenses. Evaluate complete expressions and record approved exceptions with scope, owner, rationale, and validity.
2. Configure CI to review new or changed dependencies and the release workflow to verify final artifact contents. Handle policy violations, inconclusive data, and tool errors according to approved rules.
3. Generate third-party notices and place required license texts where consumers receive the artifact. Verify packaged content for each distributed variant and associate inventory and notices with the release version.
4. Test allowed, blocked, unknown, and dual licenses, expired exceptions, transitive dependencies, and bundled components. Verify generated notices are present in final artifacts.
5. Deliver the implemented policy, report, notices, test evidence, and decisions still outstanding.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a library with terms incompatible with product distribution, generate an inventory, identify the dependency path, replace the library or obtain authorization, and add the check to CI.

## Related skills

- [sbom-and-artifact-provenance](../sbom-and-artifact-provenance/SKILL.md) for inventory and artifact linkage.
- [release-versioning-and-publishing](../release-versioning-and-publishing/SKILL.md) for packaging and publishing.
- [build-vs-buy-and-vendor-evaluation](../build-vs-buy-and-vendor-evaluation/SKILL.md) for evaluating licenses and vendors before adoption.

In a partial installation, apply equivalent minimum checks and record pending items.
