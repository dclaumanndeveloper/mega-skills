---
name: research-data-publishing-and-fair
description: "Use when preparing research datasets for FAIR publication, validating DataCite metadata, reproducibility and repository deposits. Use para publicar dados científicos segundo os princípios FAIR, preparar metadados DataCite e validar pacotes de depósito e DOI."
---

# Research data publishing and FAIR principles

To preregister hypotheses and check deviations from a study protocol, use [research-preregistration-and-study-protocols](../research-preregistration-and-study-protocols/SKILL.md).

## Part 1 — Analysis and planning

1. Inventory raw and derived data, code, documentation and associated findings. Record origin, version, owners, formats, volume, transformations, third-party rights and funder and institutional requirements.
2. Assess each FAIR dimension with evidence, gaps and actions. Check identifiers and indexing for findability, protocols and conditions for accessibility, formats and vocabularies for interoperability, licensing and provenance for reusability. Restricted data can follow FAIR principles.
3. Check purpose, lawful basis, consent where applicable, ethics approval and transfers under Brazil's LGPD and relevant rules. Inspect direct identifiers, rare combinations, free text and metadata. Pseudonymization does not guarantee anonymity. Escalate unresolved risks to the owner and block affected disclosures.
4. Compare Zenodo, Figshare, the candidate Dataverse installation and disciplinary repositories. Check current DOI, versioning, limit, embargo, controlled access and preservation policies. Justify the destination, license per component and access level per file.

In **read-only mode**, inspect available materials and write only reports without unnecessary personal data. Do not create deposits or reserve identifiers. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Preserve originals and stage a local version with an explicit file allowlist. Separate public and restricted materials. Exclude linkage keys, credentials and temporary files. Minimize or aggregate data as authorized and reassess reidentification risk and utility loss.
2. Generate a README, version history, citation instructions and dictionary covering variable, definition, type, unit, domain and missing-value codes. Document dependencies, seed where applicable, execution order and access request procedure.
3. Map repository fields to the accepted DataCite schema. Check creators, title, publisher, year, Dataset type, version, rights and relations to the paper and prior releases. Distinguish DOI reservation and registration status from version scope. Never invent identifiers. Flag pending provider fields.
4. Generate a SHA-256 manifest with relative path, size and digest for each deliverable file, excluding the manifest itself. Verify the complete inventory after copying or extracting the package. Test detection of missing, extra and modified files on copies.
5. In a clean authorized environment, check formats and dictionary, run reviewed code and compare tables and figures against reference results with justified tolerances. Record discrepancies and unexecuted steps. If restricted data are unavailable, specify what could be reproduced.
6. Before any external upload or reservation, confirm authorization for the destination and version. Inspect the public preview including names, descriptions and attachments. Test anonymous access against restrictions. Require explicit publication authorization separate from draft creation.
7. After authorized publication, verify receipt, DOI resolution, version, license, visibility and integrity of accessible files. Check remote status before retrying uncertain operations. Document failures and corrections without overwriting cited versions.

## Delivery

Deliver the FAIR matrix, package, metadata, manifest, reproduction instructions and deposit status as scoped. For a full review or audit, generate a technical report in both `.md` and `.pdf` following project-review-router. In a partial installation, follow this workflow and render Markdown to PDF with summary, evidence, severity, actions and limits. Verify files and report generation failures.

### Example

If the institution permits only aggregate statistics to be shared, prepare the approved table and a catalog without personal identifiers. Describe how to request microdata and specify which results depend on that access.

## Related skills

- [research-grant-proposal-and-funding](../research-grant-proposal-and-funding/SKILL.md)
- [scientific-article-and-jats-publishing](../scientific-article-and-jats-publishing/SKILL.md)
- [privacy-impact-assessment-and-privacy-by-design](../privacy-impact-assessment-and-privacy-by-design/SKILL.md)
- [data-quality-validation](../data-quality-validation/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
