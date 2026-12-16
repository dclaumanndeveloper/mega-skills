---
name: data-journalism-and-investigative-reporting
description: "Use when reporting a public-interest story from open data, investigating leads and tracing published figures to reproducible calculations. Use para produzir jornalismo de dados e reportagens investigativas com bases públicas, apuração de pistas, verificação de números e metodologia reproduzível."
---

# Data journalism and investigative reporting

## Part 1 — Analysis and planning

1. Turn the topic into a public-interest question. Bound the population, geography, period, unit of analysis and comparison. Record the hypothesis, alternative explanations and evidence that could disprove it. Plan the narrative without assuming the conclusion.
2. Locate relevant primary sources such as IBGE, DATASUS and Brazil's Transparency Portal. Check ownership, dictionary, coverage, updates, revisions, license and collection criteria. Check whether seemingly independent sources share the same underlying dataset.
3. Plan reporting in a matrix of `ID | claim to test | source and version | filter | calculation | independent evidence | response | status`. Identify documents and interviews needed to interpret anomalies. Record gaps without inventing figures, replies or quotes.
4. Assess underreporting, delays, classification changes, geographic differences and reidentification risk. Plan aggregation and small-group suppression for the context. Separate internal files from publishable data and protect confidential sources.

In **read-only mode**, inspect available materials and write only reports. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`. Do not change datasets, contact third parties or publish.

## Part 2 — Reporting and validation

1. Automate collection from public files and official APIs respecting limits and pagination. Record credential-free URL, parameters, date, version, count and SHA-256. Preserve permitted originals and withhold conclusions affected by missing pages or incomplete extracts.
2. In a versioned script or notebook, normalize dates, currencies, units and geographic codes. Distinguish zeros from missing values. Test join cardinality and compare counts, unmatched keys and totals before and after each join.
3. Calculate trends and rates with compatible denominators. Trace outliers to source documents and test alternative scopes. Recompute key figures independently and reconcile against official totals. Explain uncertainty and avoid inferring causality or wrongdoing from association alone.
4. Write the story linking each figure to its matrix ID, table and calculation step. Separate facts, interpretations and open questions. Prepare questions for named parties and send only with authorization. Record documented responses and keep unconfirmed allegations out of headlines.
5. Build interactive charts, maps and infographics as appropriate. Label source, date, unit, scale and missing values. Verify geographic boundaries, filters and figures against tables. Provide text alternatives, accessible tables and static versions for PDF.
6. Rerun the analysis in a clean environment with documented dependencies and commands. Reconcile headline, story, graphics and workbooks after rounding. Review identification risks including maps, hidden sheets and embedded files. Resolve discrepancies and document revisions before authorized publication.

## Delivery

Deliver the story as HTML, Markdown and PDF, publishable tables as CSV and XLSX, an evidence matrix and reproduction instructions with code and permitted sources. For a full review or audit, generate a technical report in both `.md` and `.pdf` following project-review-router when available. In standalone installations render Markdown to PDF with summary, evidence, severity, actions and limits. Verify files and report failures, restrictions and pending checks.

### Example

To investigate rising municipal school transport spending, compare inflation-adjusted costs per student served. Check for changes in coverage and review contracts before interpreting the difference.

## Related skills

- [magazine-and-newspaper-production](../magazine-and-newspaper-production/SKILL.md)
- [editorial-content-production](../editorial-content-production/SKILL.md)
- [exploratory-data-analysis-and-statistics](../exploratory-data-analysis-and-statistics/SKILL.md)
- [data-visualization-and-dashboards](../data-visualization-and-dashboards/SKILL.md)
- [script-fact-checking-and-source-verification](../script-fact-checking-and-source-verification/SKILL.md)
- [data-quality-validation](../data-quality-validation/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
