---
name: advertising-creative-testing
description: "Use when comparing paid ad creative variants, controlling delivery bias and deciding which hook, visual or CTA to rotate. Use para comparar criativos de anúncios pagos, testar ganchos e chamadas para ação e decidir a rotação das peças."
---

# Advertising creative testing

## Part 1 — Analysis and planning

1. Inventory approved assets, version IDs, usage rights, placements and fatigue history. Send production gaps to sponsored-content-production.
2. Choose one variable such as opening shot, headline or CTA. Define the business outcome, attention indicators and conversion quality guardrails.
3. Use ab-testing-experimentation for assignment, minimum effect, sample size and stopping rules. Identify platform features that automatically remix ads.

In **read-only mode**, write only reports. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Create an asset-to-ad matrix with variant, placement, audience, dates, landing page, bid and budget. Hold all factors except the chosen variable constant.
2. Prepare a native split test when available. Inspect previews, disable unplanned transformations in drafts and verify that each ad ID maps to the intended asset.
3. Check allocation, frequency and placement mix. Treat algorithmically unequal delivery as observational. Do not declare a winner from CTR alone.
4. Compare mature outcomes with the predeclared rule. Document keep, retire, retest or inconclusive decisions and propose the next rotation.

## Operational boundaries

Use authorized data and verify current account capabilities. Without access, deliver local drafts and identify pending checks. Keep new campaigns paused. Require explicit authorization for external changes, audience uploads, activation or increased spending. Confirm account, currency, cap and dates before committing funds.

## Delivery

Deliver the version matrix, exposure diagnostics, outcome comparison and rotation recommendation.

For a full review or audit generate technical reports in `.md` and `.pdf` following project-review-router. In a partial installation, follow the local workflow and render Markdown to PDF with summary, evidence, severity, actions and limits. Verify both files.

### Example

Compare video ad creative variants in a paid campaign. Two openings share a landing page but one ran only in Stories. Flag placement bias before selecting a winner.

## Related skills

- [paid-traffic-management](../paid-traffic-management/SKILL.md)
- [paid-media-performance-optimization](../paid-media-performance-optimization/SKILL.md)
- [ab-testing-experimentation](../ab-testing-experimentation/SKILL.md)
- [sponsored-content-production](../sponsored-content-production/SKILL.md)
- [social-content-performance](../social-content-performance/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
