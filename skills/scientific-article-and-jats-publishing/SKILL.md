---
name: scientific-article-and-jats-publishing
description: "Use when preparing scientific journal articles, verifying references and DOI metadata, converting manuscripts to JATS XML or assembling OJS and SciELO packages. Use para preparar artigos científicos, conferir referências e DOI, gerar JATS XML e montar pacotes para OJS e SciELO."
---

# Scientific articles and JATS publishing

To select studies and synthesize evidence in a systematic review, use [systematic-review-and-meta-analysis](../systematic-review-and-meta-analysis/SKILL.md).

To turn research findings into printed or digital conference posters, use [scientific-poster-and-conference-design](../scientific-poster-and-conference-design/SKILL.md).

To draft a scientific peer review or respond to reviewers, use [scientific-peer-review-and-rebuttal](../scientific-peer-review-and-rebuttal/SKILL.md).

To prepare research proposals under funding calls, use [research-grant-proposal-and-funding](../research-grant-proposal-and-funding/SKILL.md).

To manage academic theses, dissertations and capstones through defense and institutional deposit, use [academic-thesis-and-dissertation](../academic-thesis-and-dissertation/SKILL.md).

To communicate research findings and uncertainty to the public, use [science-communication-and-public-engagement](../science-communication-and-public-engagement/SKILL.md).

To summarize a paper in a single image for a journal, use [scientific-graphical-abstract-design](../scientific-graphical-abstract-design/SKILL.md).

To prepare research data for repository deposit under FAIR principles, use [research-data-publishing-and-fair](../research-data-publishing-and-fair/SKILL.md).

## Part 1 — Analysis and planning

1. Gather the manuscript, bibliography, figures, supplements and official journal instructions. Record guideline version and date, article type, language, limits, blinded review, formats and editorial stage. List unconfirmed requirements.
2. Map required sections and declarations. Use introduction, methods, results and discussion when appropriate. Compare numbers, units, samples and conclusions across abstract, text and tables. Refer discrepancies to authors.
3. Check author order, contributions, affiliations and correspondence. Validate ORCID check digits and confirm ownership with each author. Never infer identity from matching names.
4. Reconcile citations and references in both directions. Resolve DOIs and check publisher or Crossref records against title, authors, year and venue. Check for corrections and retractions. Distinguish mismatches, unavailable sources and references without DOIs.
5. Never fabricate results, evidence, references, identifiers, funding, disclosures or ethics approvals. Check whether sources support claims when text is available. Record unresolved issues without inferring fraud from lack of access.

In **read-only mode**, inspect materials and write only reports. Do not send confidential content to external services. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Work on versioned copies. Apply the journal's required style, such as ABNT, APA or Vancouver. Preserve scientific meaning and highlight substantive changes for author approval.
2. Select the accepted JATS version and profile. Map journal, article, contributors and affiliations to front, sections to body and references to back. Use unique IDs and check each xref, including every target in multi-ID rid values.
3. Link images, captions, descriptions, structured tables and equations in MathML or an accepted format. Check symbols, exponents, notes, callouts and file paths. Generate PDF, HTML, DOCX and LaTeX as requested and compare each output to the original.
4. Validate XML against a trusted local schema for the chosen profile with external entity access disabled. Run destination-specific rules. Test mismatched DOIs, orphan references, missing figures and duplicate IDs on disposable copies.
5. For OJS, package files and metadata according to journal workflow. For blinded review, separate the title page and check properties, comments, revision history and supplements. For SciELO, prepare XML and assets under the required SciELO Publishing Schema version and validate the package.
6. Generate Crossref deposit metadata separately from JATS. Check the publisher-assigned DOI, landing URL and required fields against the deposit schema. Block incomplete drafts. Require explicit authorization for each submission, publication or deposit and check the response before retrying.

## Delivery

Deliver the compliance matrix, checked bibliography with open issues, editable sources, packages and results by tool and version. Identify unexecuted tests. For a full review or audit, generate a technical report in both `.md` and `.pdf` following project-review-router. In a partial installation, follow this workflow and render Markdown to PDF with summary, evidence, severity, actions and limits. Verify files and report generation failures.

### Example

If a DOI resolves to another article, record the mismatch, preserve the original reference and request confirmation before replacing the identifier.

## Related skills

- [editorial-content-production](../editorial-content-production/SKILL.md)
- [accessible-math-and-scientific-notation](../accessible-math-and-scientific-notation/SKILL.md)
- [digital-scholarly-editions-and-tei](../digital-scholarly-editions-and-tei/SKILL.md)
- [magazine-and-newspaper-production](../magazine-and-newspaper-production/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
