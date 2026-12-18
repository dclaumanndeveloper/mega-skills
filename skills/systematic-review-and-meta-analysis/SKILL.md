---
name: systematic-review-and-meta-analysis
description: "Use when planning systematic literature reviews, screening studies, documenting PRISMA selection and conducting meta-analysis. Use para revisão sistemática da literatura, triagem de estudos, fluxograma PRISMA e meta-análise de evidências."
---

# Systematic literature review and meta-analysis

To draft a scientific peer review or respond to reviewers, use [scientific-peer-review-and-rebuttal](../scientific-peer-review-and-rebuttal/SKILL.md).

## Part 1 — Analysis and planning

1. Confirm the review type and question. Use PICO (population, intervention, comparator and outcome) for effects or PCC (population, concept and context) for scoping reviews. Select applicable reporting guidance such as PRISMA 2020 or PRISMA-ScR.
2. Before screening, version the protocol with eligibility and exclusion criteria, designs, outcomes, follow-up times, reviewers and conflict resolution. Date and justify amendments. Claim public registration only with evidence.
3. Select relevant databases such as PubMed, Scopus and SciELO. Adapt controlled terms, synonyms and operators to each interface. Justify filters and test retrieval of known studies. Include grey literature and citation tracking where appropriate.
4. Define the extraction form, design-specific risk-of-bias tool and synthesis plan. Specify effect measures, model, missing data handling, dependencies, subgroups and sensitivity analyses before examining results.

In **read-only mode**, audit materials without changing databases, decisions or protocols. Write only reports. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Run searches with authorized access. Log exact query, platform, date, filters and count per source. Import BibTeX, RIS and CSV while preserving originals and IDs. List unavailable databases separately from zero-result searches.
2. Compare DOI, PMID and normalized metadata. Maintain a reversible duplicate map and review uncertain matches. Link distinct reports of the same study without discarding follow-ups or counting participants twice.
3. Assist title and abstract screening followed by full-text review. Record independent human reviewer decisions, escalate conflicts and keep pending decisions explicit. Document one primary reason per full-text exclusion. Separate unretrieved reports.
4. Extract design, sample, groups, outcomes, time, units, estimates and uncertainty with source page or table. Verify extraction with another reviewer. Never fabricate data, references or assessments. Identify derived values and formulas.
5. Justify domain-level risk of bias with evidence, using for example RoB 2 for randomized trials or ROBINS-I for nonrandomized intervention studies. Distinguish risk of bias from certainty of evidence per outcome.
6. Pool only comparable studies after checking scales, direction, variances and independence. Account for shared arms and repeated measures. If pooling is inappropriate, provide a structured narrative synthesis and explain why.
7. In a reproducible script, document model and estimator, individual and pooled effects, confidence intervals, heterogeneity (I² and, where applicable, τ²) and sensitivity. Generate a forest plot. Use a funnel plot only with sufficient studies and interpret asymmetry without assuming publication bias.
8. Generate the PRISMA diagram from the decision log. Reconcile records, reports and studies at each stage. Check exclusion totals, IDs and denominators. Recalculate one estimate and compare tables and plots with the recorded run.

## Delivery

Deliver the protocol, searches, duplicate map, decisions, extraction, risk of bias, flow diagram, synthesis, scripts and versions as scoped. Report gaps and unexecuted steps. For a full review or audit, generate a technical report in both `.md` and `.pdf` following project-review-router. In a partial installation, follow this workflow and render Markdown to PDF with summary, methods, evidence, severity, actions and limits. Verify files and report generation failures.

### Example

Two papers describe the same trial at six and twelve months. Record two reports and one study. Use the prespecified time point for the primary analysis.

## Related skills

- [scientific-article-and-jats-publishing](../scientific-article-and-jats-publishing/SKILL.md)
- [exploratory-data-analysis-and-statistics](../exploratory-data-analysis-and-statistics/SKILL.md)
- [script-fact-checking-and-source-verification](../script-fact-checking-and-source-verification/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
