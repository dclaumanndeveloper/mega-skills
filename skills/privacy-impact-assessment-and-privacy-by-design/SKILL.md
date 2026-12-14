---
name: privacy-impact-assessment-and-privacy-by-design
description: "Use when assessing the privacy impact of a new feature, system, or data use before building it: personal data mapping, legal basis, minimization, risks, safeguards, and a documented decision (DPIA/RIPD). Use para avaliar o impacto à privacidade de uma nova funcionalidade, sistema ou uso de dados antes de construí-lo: mapeamento de dados pessoais, base legal, minimização, riscos, salvaguardas e decisão documentada (DPIA/RIPD)."
---

# Privacy impact assessment and privacy by design

Use this skill to **decide and document how personal data will be used before building**. See [privacy-rights-and-consent-management](../privacy-rights-and-consent-management/SKILL.md) for requests and consent, [data-loss-prevention](../data-loss-prevention/SKILL.md) for export leakage, [security-threat-modeling](../security-threat-modeling/SKILL.md) for threats, [ai-governance-and-risk-management](../ai-governance-and-risk-management/SKILL.md) for AI risk, and [differential-privacy-for-analytics](../differential-privacy-for-analytics/SKILL.md) for statistical protection. Record issues requiring legal or data protection review.

## Part 1 — Review and planning

1. Describe the proposal, objective, beneficiaries, features, volume, audience (including children and other vulnerable groups), and consequences if the proposal does not proceed. Identify personal data, sensitive data, and automated decisions, and establish whether an impact assessment is required or recommended.
2. Map personal data flows. Record fields, sources, necessity, storage, access, recipients (including processors and international transfers), retention, and deletion.
3. Identify the lawful basis per purpose, such as consent, contract, legal obligation, legitimate interests, or credit protection. For legitimate interests, document necessity and balancing against data subject rights.
4. List reasonable expectations and uses that people would find unexpected or unwelcome. Refer legal questions to the designated data protection owner.

In **read-only mode**, deliver findings as `Severity | Source | Evidence | Applicability/Status | Recommended action` without changing the project.

## Part 2 — Implementation and validation

1. Minimize collection and retention. Use aggregation, pseudonymization, or anonymization where sufficient, separate identifying data from analytical data, and remove fields without a defined purpose.
2. Assess risks to people, including unauthorized access, repurposing, discrimination, exposure, loss of control, and unfair decisions. Rate likelihood and severity with rationale.
3. Specify safeguards per risk, including technical measures (encryption, access controls, access logs, and masking), organizational measures (training and processor agreements), and transparency measures (clear notices, a rights channel, and an option to decline). Record residual risk and who accepts it.
4. Default to the most protective settings. Separate consent by purpose, make withdrawal as easy as granting consent, and explain choices in plain language.
5. Document whether to proceed, proceed conditionally, redesign, or stop. Record the decision owner, date, and review schedule. Escalate high residual risk internally and consult the data protection authority before starting if required.
6. Convert conditions into verifiable backlog items and check them at launch using [privacy-rights-and-consent-management](../privacy-rights-and-consent-management/SKILL.md). Reassess changes in purpose, data, providers, or scale.

## Deliverables

Deliver the processing description, data map, lawful bases, risk ratings, safeguards and residual risk, documented decision and owner, launch conditions, and reassessment schedule.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For recommendations based on usage history, document the fields used, replace direct identifiers with pseudonyms, limit retention to 90 days, offer one-tap personalization opt-out, and record the residual risk accepted by the owner before launch.

## Related skills

- [privacy-rights-and-consent-management](../privacy-rights-and-consent-management/SKILL.md) for fulfilling requests after launch.
- [security-threat-modeling](../security-threat-modeling/SKILL.md) for threats to the data under review.
- [ai-governance-and-risk-management](../ai-governance-and-risk-management/SKILL.md) for evaluating AI systems that use personal data.

In a partial installation, apply equivalent minimum checks and record pending items.
