---
name: sbom-and-artifact-provenance
description: "Use when generating release SBOMs, signing artifacts, or producing and verifying build provenance. Use ao gerar SBOMs, assinar artefatos e verificar a proveniência de builds."
---

# SBOM and release artifact signing

## Part 1 — Reading and planning

1. Read the build and release workflows, the manifests and the artifact destinations. Inventory the packages, binaries and images actually distributed, and identify the commit, pipeline and digest of each output.
2. Define the SBOM format, SPDX or CycloneDX, and its scope per artifact type. Identify the transitive dependencies, embedded components and system packages that must appear, plus the tool's known limitations.
3. Define which repositories, workflows, identities, issuers and references are trusted. Document where to store SBOMs, signatures and attestations and where verification must block promotion or installation.
4. Deliver the inventory, the gaps with evidence and the rollout plan. For audit requests, finish after the report.

## Part 2 — Implementation and testing

1. Generate the SBOM from the final artifact or from build metadata that represents the distributed components. Validate the document against its schema and compare a sample with the packaged contents. Tie the document to the artifact's version and digest.
2. Sign the immutable digest with the platform's mechanism or a tool such as Sigstore. Restrict issuance to authorized CI identities. Use short-lived credentials where available, or keys protected by a key management service.
3. Issue the provenance attestation in the build context, with the output digest, code origin, revision and builder identity. Keep the digest binding when publishing or promoting the artifact, and keep credentials and other sensitive data out of the metadata.
4. Configure the consumer or CI to verify the digest, the signature, the issuer, the expected identity and the required provenance claims before using the artifact. Define how to record failures and how to recover from a partial publication or a revoked identity.
5. Validate a correct artifact and, with disposable samples, confirm the rejection of altered artifacts, missing signatures, an identity outside the policy and an attestation bound to a different digest. Check that every published variant has the required documentation and evidence.
6. Deliver the configuration, the trust policy and the test results, with verification commands and observed limitations.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For each release, generate the SBOM, sign the artifact, publish the build provenance and verify the signature and origin before promoting the artifact to production.

## Related skill

- [release-versioning-and-publishing](../release-versioning-and-publishing/SKILL.md) for versioning, packaging and publishing releases.

In a partial installation, apply the equivalent minimum checks and record what is pending.
