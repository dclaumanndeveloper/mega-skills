---
name: synthetic-media-provenance
description: "Use when recording or verifying provenance for AI-generated or edited media and preparing public disclosures. Use ao verificar a proveniência e rotular mídia gerada ou modificada por IA."
---

# Provenance and transparency of AI-generated media

## Part 1 — Reading and diagnosis

1. Identify the master file, the delivery versions and the images, voices and scenes generated or modified by AI. Gather the available evidence of origin and editing and record what is still unknown.
2. Consult each destination's current disclosure requirements and identify where the statement appears to the public. Define the text, language and position according to the format and purpose of the publication.
3. Determine which formats and tools allow attaching and verifying C2PA credentials. Record who can sign and which metadata may be public. For audit requests, deliver the gaps and the acceptance criteria.

## Part 2 — Implementation and validation

1. Keep a versioned manifest with the file reference, the digest, the origin of the components and the relevant transformations. For C2PA credentials, use the claims the tool supports and sign the delivery file after the edits.
2. Verify the credential's binding to the file, the state of the signature and the signer's identity per the trust policy. Record declared claims, verified evidence and gaps separately. A valid signature demonstrates the integrity of the claims associated with the file.
3. Prepare the public disclosure according to the channel, including visible text, description or the official field where applicable. Describe specifically what was generated or altered and avoid exposing private production data.
4. After converting or exporting, verify the credential again. For authorized publications, check the statement and the availability of the metadata in the version the platform delivers. If the platform strips the credentials, record the limitation and confirm the disclosure on the destination channel.
5. Deliver the manifest, the verification result and the disclosure text per channel. Identify the versions and checks still pending.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

When publishing an AI-generated image, record the tool, the prompt and the edits, include the provenance metadata and the public disclosure and verify that the information survives export.

## Reference and related skills

- [C2PA — Coalition for Content Provenance and Authenticity](https://c2pa.org/) for manifests, signatures and verification.
- [media-asset-and-rights-management](../media-asset-and-rights-management/SKILL.md) for usage rights and version records.
- [video-quality-control-and-export](../video-quality-control-and-export/SKILL.md) to check the final file.
- [image-production-and-editing](../image-production-and-editing/SKILL.md) for AI-generated images and their disclosure.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
