---
name: research-preregistration-and-study-protocols
description: "Use when preregistering research on OSF or AsPredicted, preparing Registered Reports or auditing deviations from a study protocol. Use para pré-registro de pesquisas, elaboração de protocolos científicos e comparação entre análises planejadas e executadas."
---

# Research preregistration and study protocols

To prepare consent and assent documents for human research ethics review, use [research-informed-consent-and-ethics](../research-informed-consent-and-ethics/SKILL.md).

To design and pretest scientific questionnaires and check scoring, use [scientific-survey-and-questionnaire-design](../scientific-survey-and-questionnaire-design/SKILL.md).

## Part 1 — Analysis and planning

1. Identify design, team, destination and study stage. Use dated evidence to reconstruct data collection, data access, knowledge of outcomes and analyses already performed. For existing data, disclose what each investigator already knew. Flag uncertain dates and never backdate decisions.
2. Assign IDs to questions and hypotheses. Define population, unit of analysis, variables, comparison, expected direction where relevant, primary and secondary outcomes, instruments and measurement windows.
3. Specify recruitment, inclusion, exclusion and stopping rules. Justify sample size by precision, power or another suitable criterion. Record assumptions, anticipated attrition and dependencies between observations. Never fabricate missing parameters.
4. Map each hypothesis to its model, contrast, covariates, transformations, missing data, outliers, multiplicity and decision criteria. Anticipate biases and safeguards. Define alternatives for assumption failures before seeing results.
5. Check ethics, consent, privacy, mandatory registration and institutional authorization requirements. Separate documented approvals from pending items. General preregistration does not replace study-specific requirements.

In **read-only mode**, preserve documents, data and records. Write only reports. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Draft the protocol and matrix `ID | Hypothesis | Outcome | Sample | Analysis | Criterion | Status`. Separate confirmatory plans from exploration. Identify decisions informed by known results and specify what can still be registered prospectively.
2. Check the current form for the selected OSF or AsPredicted workflow. Map sections, authors, limits, attachments and available access options. Flag unverified fields. Check the release copy for personal data or embargoed materials.
3. For Registered Reports, prepare Stage 1 with rationale, methods, analysis plan and journal criteria. At Stage 2, compare findings and execution against the version accepted in principle when documented. Never assume editorial acceptance.
4. Test consistency with synthetic data or abstract examples. Check that each hypothesis has a defined analysis and that exclusions, stopping boundaries and missing data lead to reproducible decisions. Record unexecuted tests.
5. Preserve the dated final version and attachments. Require explicit authorization before submission or publication. Claim confirmed registration only with a receipt or verifiable identifier and platform timestamp. Distinguish draft, submission, registration and public release.
6. Keep separate amendments with date, author, rationale, previous version and knowledge of outcomes at that time. Compare protocol, code, reports and manuscript by ID. Identify omitted, added or modified analyses, including changes in outcomes and samples. Record impact and evidence without inferring intent.

## Delivery

Deliver the protocol, matrix, prepared fields, timeline and deviation table as scoped. For a full review or audit, generate a technical report in both `.md` and `.pdf` following project-review-router. In a partial installation, follow this workflow and render Markdown to PDF with summary, evidence, severity, actions and limits. Verify files and report generation failures.

### Example

If the team selected a subgroup after inspecting results, retain the original analysis in the history and label the new comparison exploratory. A later amendment cannot make it preregistered.

## Related skills

- [research-data-publishing-and-fair](../research-data-publishing-and-fair/SKILL.md)
- [research-grant-proposal-and-funding](../research-grant-proposal-and-funding/SKILL.md)
- [systematic-review-and-meta-analysis](../systematic-review-and-meta-analysis/SKILL.md)
- [exploratory-data-analysis-and-statistics](../exploratory-data-analysis-and-statistics/SKILL.md)
- [scientific-article-and-jats-publishing](../scientific-article-and-jats-publishing/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
