---
name: product-pricing-and-packaging
description: "Use when defining or changing product pricing and packaging: value metrics, plan tiers, price points, discounts, price tests, and migration of existing customers. Use para definir ou mudar a precificação e a embalagem de um produto: métrica de valor, planos, preços, descontos, testes de preço e migração de clientes existentes."
---

# Product pricing and packaging

Use this skill to decide **what to charge for and how to package it**. See [subscription-billing](../subscription-billing/SKILL.md) for billing implementation, [subscription-entitlements-and-quotas](../subscription-entitlements-and-quotas/SKILL.md) for plan access and quotas, [ab-testing-experimentation](../ab-testing-experimentation/SKILL.md) for experiments, [customer-feedback-and-voice-of-customer](../customer-feedback-and-voice-of-customer/SKILL.md) for customer feedback, and [build-vs-buy-and-vendor-evaluation](../build-vs-buy-and-vendor-evaluation/SKILL.md) for vendor decisions.

## Part 1 — Review and planning

1. Define the goal, such as growing the customer base, increasing revenue per customer, reducing churn, or entering a new segment. List constraints, including existing contracts, cost to serve, competitors, and legal or platform rules.
2. Identify who receives value, what task the product solves, which alternatives customers use, and what they save or gain. Use interviews, usage, and sales data alongside cost and competitor data.
3. Calculate the cost to serve per customer and unit of usage, including infrastructure, support, AI models, and third-party services. Check margins under heavy usage.
4. Establish the baseline for plans, prices, discounts, conversion, revenue per customer, retention by plan, and reasons for cancellation and downgrade.

In **read-only mode**, deliver findings as `Severity | Origin | Evidence | Applicability/Status | Recommended action` without changing the project.

## Part 2 — Implementation and validation

1. Choose a value metric that grows with the benefit customers receive, such as seats, volume, projects, or outcomes. Prefer a unit customers can understand, measure, and forecast.
2. Design a small set of tiers for distinct segments, including an entry tier and a higher-value tier. Give each tier a clear purpose and set upgrade thresholds where customer value increases.
3. Set prices using willingness-to-pay ranges from sensitivity research, alternatives, and tests. Consider margins, price anchoring, and rounding. Define consistent discount policies for volume, annual billing, or nonprofits.
4. Test with new customers or a limited segment before broad release. Compare conversion, revenue per customer, and retention using [ab-testing-experimentation](../ab-testing-experimentation/SKILL.md). Check legal and transparency requirements for offering different prices to different audiences.
5. Plan migration for existing customers. Honor current agreements and retain prior prices for the agreed period. Give advance notice, explain the benefit, and offer a way to opt out. Align sales, support, and finance before announcing the change.
6. Implement versioned plans using [subscription-billing](../subscription-billing/SKILL.md) and [subscription-entitlements-and-quotas](../subscription-entitlements-and-quotas/SKILL.md). Monitor conversion, revenue per customer, cancellations, downgrades, and margin. Review the structure periodically.

## Delivery

Deliver the goal and constraints, value and cost analysis, value metric, tier and price rationale, discount policy, experiment plan, migration and communications plan, and tracking metrics.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a per-seat product where a few customers generate high AI costs, add a monthly usage allowance to the middle tier. Test with new customers for 60 days, honor existing prices for six months, and monitor margin by plan.

## Related skills

- [subscription-billing](../subscription-billing/SKILL.md) for implementing billing.
- [subscription-entitlements-and-quotas](../subscription-entitlements-and-quotas/SKILL.md) for plan limits and access.
- [ab-testing-experimentation](../ab-testing-experimentation/SKILL.md) for validating prices with experiments.
- [customer-feedback-and-voice-of-customer](../customer-feedback-and-voice-of-customer/SKILL.md) for understanding what customers value.

In a partial installation, apply equivalent minimum checks and record open items.
