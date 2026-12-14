---
name: conversion-optimization-and-landing-pages
description: "Use when designing, reviewing, or improving landing pages and conversion funnels: value proposition, page structure, forms, social proof, performance, measurement, and iteration. Use para projetar, revisar ou melhorar páginas de captação e funis de conversão: proposta de valor, estrutura da página, formulários, prova social, desempenho, medição e iteração."
---

# Conversion optimization and landing pages

Guide visitors toward a specific action such as signing up, buying, making contact, or downloading. Use [product-analytics-instrumentation](../product-analytics-instrumentation/SKILL.md) for event tracking, [ab-testing-experimentation](../ab-testing-experimentation/SKILL.md) for controlled experiments, [technical-seo-and-indexing](../technical-seo-and-indexing/SKILL.md) for search discovery, [frontend-performance-optimization](../frontend-performance-optimization/SKILL.md) for performance, [email-marketing-campaigns](../email-marketing-campaigns/SKILL.md) for nurturing leads, and [editorial-content-production](../editorial-content-production/SKILL.md) for copy.

## Part 1 — Review and planning

1. Choose one primary action per page. Identify the audience, traffic source, and what the audience expects from the ad, search result, email, or referral. Carry that promise through to the page.
2. Measure visits, scroll depth, clicks, form starts and completions, conversion by source and device, and drop-off points. Review the page on a phone, on a slow connection, and with a screen reader.
3. Use data and customer conversations to identify what visitors misunderstand and what objections keep them from acting.
4. Review consent for cookies and tracking, required terms, brand constraints, and accessibility requirements.

In **read-only mode**, deliver findings about the current page and funnel as `Severity | Origin | Evidence | Applicability/Status | Recommended action` without changing the project.

## Part 2 — Implementation and validation

1. State the offer, audience, main benefit, and evidence near the top. Use a clear headline in the customer's language.
2. Structure the page around the decision. Explain the benefit and how the offer works, show verifiable testimonials, figures, or authorized logos, address common objections, and repeat a visible call to action with a clear verb.
3. Ask only for fields needed for the next step. Use visible labels, clear validation, autofill, and specific error messages. Explain how the data will be used and how to cancel.
4. Ensure fast loading, mobile usability, optimized images, and stable layout using [frontend-performance-optimization](../frontend-performance-optimization/SKILL.md). Avoid intrusive pop-ups, fake counters, artificial urgency, and hidden cancellation.
5. Track funnel events and acquisition source in line with consent. Test one change at a time with sample size and duration defined in advance, as described in [ab-testing-experimentation](../ab-testing-experimentation/SKILL.md).
6. Measure conversion through to the final outcome, such as activation or a sale, plus cost per conversion and retention. Record experiments, results, and lessons, and review the funnel periodically.

## Delivery

Deliver the funnel diagnosis and drop-off points, the page or proposed changes with hypotheses, the event and goal specification, the test plan, and a record of results and lessons.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If 70% of visitors abandon an eight-field signup form, cut it to three fields, explain how the data is used, test both versions for two weeks, and track how many signups activate their accounts.

## Related skills

- [ab-testing-experimentation](../ab-testing-experimentation/SKILL.md) for controlled testing.
- [product-analytics-instrumentation](../product-analytics-instrumentation/SKILL.md) for measuring the funnel.
- [email-marketing-campaigns](../email-marketing-campaigns/SKILL.md) for nurturing signups.
- [user-onboarding-and-activation](../user-onboarding-and-activation/SKILL.md) for the experience after signup.

In a partial installation, apply equivalent minimum checks and record open items.
