---
name: media-asset-and-rights-management
description: "Use when organizing or versioning media assets or checking usage rights before publication. Use ao versionar ativos de mídia e verificar direitos de uso por destino."
---

# Media asset and usage rights management

To archive editable projects and test reopening on another workstation, use [audiovisual-project-archiving-and-preservation](../audiovisual-project-archiving-and-preservation/SKILL.md).

## Part 1 — Reading and diagnosis

1. Inventory images, videos, music, fonts, voices and other embedded assets. Record origin, rights holder or supplier, version and place of use. Include template elements and generated assets where applicable.
2. Check the licenses and authorizations of the version used. Record permitted uses, channels, territories, term, attribution and restrictions on adaptation or redistribution. Escalate missing or conflicting terms to the person responsible for the decision.
3. Define how to identify versions, keep proofs with restricted access and relate each publication to the assets used. For audit requests, deliver the inventory with evidence, open items and proposed actions.

## Part 2 — Implementation and validation

1. Reuse the project's storage and versioning flow. Assign a stable identifier to the asset and link each version to its origin, to the file or digest and to the rights evidence. Preserve the reference to the version used when there is a replacement.
2. Generate a manifest per video or piece with the versions actually embedded, including in batch exports. Record channel, format and purpose, such as organic post or ad, and compare with the applicable authorization.
3. Before publishing, check term, scope and attribution. Flag assets without enough evidence for replacement or review. Record the decisions and, after a replacement, verify the export and the manifest again.
4. Test cases of an unregistered asset, an expired license, a channel change, required attribution and replacement. Check the exported content and where the attribution will be shown. Deliver the versioned inventory, the manifests and the open rights items per destination.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Before publishing a video with third-party music, check the asset's license for the destination and the term date, record the version used and replace whatever lacks usage rights.

## Related skills

- [template-based-video-rendering](../template-based-video-rendering/SKILL.md) to link assets to batch renders.
- [social-content-publishing](../social-content-publishing/SKILL.md) to publish authorized pieces.
- [synthetic-media-provenance](../synthetic-media-provenance/SKILL.md) to record the provenance of synthetic media.
- [image-production-and-editing](../image-production-and-editing/SKILL.md) to edit and export still images.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
