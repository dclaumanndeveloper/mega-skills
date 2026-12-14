---
name: customer-feedback-and-voice-of-customer
description: "Use when collecting and analyzing customer feedback (surveys, NPS, support tickets, reviews) and turning it into prioritized product and engineering decisions, and organizing the support operation (triage, knowledge base, escalation to engineering). Use para coletar e analisar o feedback de clientes (pesquisas, NPS, tickets de suporte, avaliações) e transformá-lo em decisões priorizadas de produto e engenharia, e para organizar a operação de suporte (triagem, base de conhecimento, escalonamento)."
---

# Customer feedback and voice of the customer

Collect customer feedback at scale and act on it. Use [usability-testing-and-ux-research](../usability-testing-and-ux-research/SKILL.md) for user research, [product-analytics-instrumentation](../product-analytics-instrumentation/SKILL.md) for usage events, [agile-planning-and-estimation](../agile-planning-and-estimation/SKILL.md) for backlog planning, [text-classification-and-nlp-pipelines](../text-classification-and-nlp-pipelines/SKILL.md) for text classification, and [privacy-rights-and-consent-management](../privacy-rights-and-consent-management/SKILL.md) for privacy.

## Part 1 — Review and planning

1. Decide what to learn and who will act on the results. List existing sources, including support tickets, surveys, store reviews, social comments, sales conversations, and cancellation data.
2. Assess each source's bias. Identify who responds, who stays silent, and which audiences use each channel. Combine sources and check reported experiences against usage data.
3. Choose a standard satisfaction or effort measure such as NPS or CSAT. Ask soon after the relevant action, add a short open question, and limit survey frequency. Use neutral questions that cover one idea each and decide in advance how to use the results.
4. Review consent, purpose, anonymization before internal sharing, retention, and handling of personal data in free text.

In **read-only mode**, deliver findings as `Severity | Origin | Evidence | Applicability/Status | Recommended action` without changing the project.

## Part 2 — Implementation and validation

1. Keep feedback in one searchable location. Record the source, date, customer segment, product or area, and original text.
2. Use a simple reviewed taxonomy for themes such as problems, requests, praise, and questions. Label samples by hand or use validated automated classification. Count by theme and segment in addition to total volume.
3. Estimate impact by customer count, revenue or churn risk, frequency, and severity. Give greater weight to issues that block usage and affect the target audience.
4. Create backlog items with representative quotes, counts, a statement of the customer problem that leaves room for different solutions, and a metric for improvement.
5. Close the feedback loop. Let customers know when their requests are delivered, offer detractors a direct contact, and publish improvements driven by feedback.
6. Define support ticket categories, priorities, response targets, triage scripts, and engineering escalation criteria. Include reproduction details, version, impact, and logs with unnecessary personal data removed. Turn recurring questions into knowledge base articles with owners and review dates. Measure first-contact resolution, resolution time, and tickets avoided by the articles.
7. Track trends by theme and segment and examine how changes affect satisfaction and churn. Review the process and survey questions quarterly.

## Delivery

Deliver the sources and their biases, collection instrument, taxonomy, impact report by theme and segment, prioritized backlog with evidence, and a plan to follow up with customers. When support is in scope, include triage, escalation, and knowledge base materials.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If churn rises, compare cancellation reasons with support tickets from the last 90 days. Group them by theme, identify a segment affected by data import failures, create a backlog item with supporting quotes, and notify those customers after the fix.

## Related skills

- [usability-testing-and-ux-research](../usability-testing-and-ux-research/SKILL.md) for investigating problems with users.
- [product-analytics-instrumentation](../product-analytics-instrumentation/SKILL.md) for checking feedback against usage data.
- [agile-planning-and-estimation](../agile-planning-and-estimation/SKILL.md) for prioritizing the backlog.

In a partial installation, apply equivalent minimum checks and record open items.
