---
name: desktop-release-and-distribution
description: "Use when shipping native Windows, macOS, or Linux desktop installers through a store, download site, or update feed, including MSIX/MSI, Developer ID notarization, and Linux repository packages. Use ao distribuir instaladores desktop nativos para Windows, macOS ou Linux por loja, download direto ou canal de atualização."
---

# Native desktop release and distribution

## Part 1 — Reading and planning

1. Map the OS and CPU matrix, package identity, install scope, current stable versions, updater behavior, and destinations. Record the toolchain, signing identity by secure reference, and channel owner for each target.
2. Select formats and trust checks based on the distribution channel and the existing install base.

| Target | Packaging and verification |
| --- | --- |
| Windows | Use MSIX or MSI as appropriate. Verify publisher identity, signature and timestamp for directly distributed packages, and the intended per-user or per-machine install behavior. |
| macOS | For direct distribution, sign with the appropriate Developer ID identity, notarize the submission, and staple the ticket to the supported artifact. For Mac App Store delivery, verify store signing and entitlements instead. |
| Linux | Match the package to the supported distributions or store. For DEB/RPM repositories, verify repository metadata and package trust under the target package manager. For direct downloads, verify the published signature or authenticated checksum. |

3. Plan clean install, upgrade from supported releases, interruption, and migration recovery. Define promotion thresholds and identify clients already migrated separately from clients that can still stay on the prior version.
4. In review-only mode, deliver the matrix and findings as `Severity | Source | Evidence | Applicability/Status | Recommended action` without changing CI or release state.

## Part 2 — Implementation and validation

1. Build from a traceable revision and record version, OS, architecture, package identity, and final digest after signing and notarization. Inject signing credentials through the existing secret store. Verify the final artifact using the target platform's trust checks.
2. On clean environments, exercise install, first launch, upgrade with representative user data, interrupted update, and uninstall where applicable. Use [Desktop end-to-end testing](../desktop-end-to-end-testing/SKILL.md) for user journeys. If data migration is incompatible with downgrade, test a compatible recovery build or a verified restore on a copy. Keep the prior installer available for compatible clients.
3. Stage immutable artifacts by version and platform. On retry, reconcile the destination's submission state and artifact identity, resume missing work, and stop on a digest conflict. Verify remote artifacts before publishing channel metadata, or use the store's staged promotion mechanism.
4. For authorized publication, promote the validated artifacts to a test or limited audience where supported. Retrieve the release through the intended channel and verify the version, signature, and artifact selection from a client. Expand only after the defined checks pass.
5. Rehearse stopping promotion, withdrawing a faulty update where supported, and recovering already-upgraded clients. Verify channel metadata as clients see it after cache refresh. Deliver artifact IDs, verification evidence, rollout state and pending work by target.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If CI stops after uploading a signed Windows installer, find the existing package by version and verify its digest before resuming other targets. Keep the stable channel on the previous release until the full matrix passes. If the new build changed local data incompatibly, rehearse recovery with a compatible build or a tested restore before promotion.

Use [Release versioning and publishing](../release-versioning-and-publishing/SKILL.md) for shared versioning and publishing conventions. In a partial installation, apply equivalent minimum checks and record pending work.
