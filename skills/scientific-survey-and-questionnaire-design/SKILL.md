---
name: scientific-survey-and-questionnaire-design
description: "Use when designing scientific surveys, pretesting questionnaires, checking response scales, skip logic and scoring or assessing reliability. Use para criar e revisar questionários científicos, pré-testar perguntas e avaliar escalas, ramificações, pontuação e confiabilidade."
---

# Scientific survey and questionnaire design

To code accounts and analyze themes in interviews, focus groups or open-ended responses, use [qualitative-research-and-thematic-analysis](../qualitative-research-and-thematic-analysis/SKILL.md).

## Part 1 — Analysis and planning

1. Confirm objective, population, language, administration mode, time budget and intended use of responses. Map each objective to a dimension, variable, question and analysis. Remove collection without a defined purpose.
2. Check existing instruments, licensing, version, population studied and administration rules. Document adaptations and translations. Never assume validity evidence transfers to another version or population.
3. Choose formats and scales, including Likert-type items where relevant. Define recall period, anchors and option order. Review leading wording, double negatives, double-barreled questions, gaps, overlapping alternatives and order effects.
4. Check protocol, ethics requirements, consent, accessibility and privacy. Verify automatic email and identifier collection before promising anonymity. Plan cognitive interviews and a pilot with target audience profiles, revision criteria and a change log.

In **read-only mode**, preserve instruments, responses and settings. Write only reports without personal identifiers. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Generate a versioned questionnaire with instructions, sections and stable IDs. Build a dictionary with wording, dimension, type, options, codes, required status, display condition and scoring rule. Distinguish planned skips, refusals, missing responses and valid zero values.
2. Map eligibility, branching and exit paths. For Google Forms, Microsoft Forms or LimeSurvey, confirm features and limits of the selected version. Prepare an authorized private draft or field-by-field setup guide where import is unsupported. Require explicit authorization to publish or invite participants.
3. With separate synthetic data, test each path, consent refusal where applicable, backtracking and changed answers. Detect loops, unreachable items, required hidden fields and stale values. Check keyboard, screen reader and mobile use.
4. Implement scoring by dimension under the manual or protocol. For reverse-coded items with consecutive codes, use minimum + maximum − response only on valid values. Test endpoints, weights and minimum answered items. Never impute missing values without a justified rule.
5. In interviews, ask how respondents interpreted each question and selected an answer. With authorized real pilot data, examine time, dropout, contradictions and missingness by path using respondents shown the item as denominator. Preserve raw data and document revisions and retests.
6. For multi-item scales, examine dimensionality and assumptions before estimating internal consistency per dimension with alpha or omega. Report sample, method and uncertainty. Assess stability only with suitable repeated measurements. Never claim validity based on a coefficient, synthetic data or navigation tests.
7. Export the instrument as PDF and the dictionary and authorized data as CSV, XLSX or JSON as requested. Reopen files, check character encoding, IDs, missing codes and counts and recompute reference scores. Identify pending steps and evidence limits.

## Delivery

Deliver the instrument, routing map, dictionary, scoring rules, pretest plan and available results. For a full review or audit, generate a technical report in both `.md` and `.pdf` following project-review-router. In a partial installation, follow this workflow and render Markdown to PDF with summary, evidence, severity, actions and limits. Verify files and report generation failures.

### Example

If only recent users rate the service, exclude others from the rating nonresponse denominator. When the initial answer changes to “did not use”, check that the previous rating no longer contributes to the score.

## Related skills

- [research-informed-consent-and-ethics](../research-informed-consent-and-ethics/SKILL.md)
- [research-preregistration-and-study-protocols](../research-preregistration-and-study-protocols/SKILL.md)
- [complex-forms-and-multistep-flows](../complex-forms-and-multistep-flows/SKILL.md)
- [usability-testing-and-ux-research](../usability-testing-and-ux-research/SKILL.md)
- [exploratory-data-analysis-and-statistics](../exploratory-data-analysis-and-statistics/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
