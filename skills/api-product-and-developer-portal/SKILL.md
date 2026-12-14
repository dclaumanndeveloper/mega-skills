---
name: api-product-and-developer-portal
description: "Use when offering an API as a product: developer portal, onboarding, API keys, plans and quotas, sandbox, versioning and deprecation policy, support, and usage analytics. Use ao oferecer uma API como produto: portal do desenvolvedor, onboarding, chaves de API, planos e cotas, ambiente de testes, política de versões e descontinuação, suporte e métricas de uso."
---

# API as a product and the developer portal

This skill covers the **experience and operation of a public or partner API**. The technical design of routes lives in [rest-api-design](../rest-api-design/SKILL.md), documentation and SDKs in [api-documentation-and-sdks](../api-documentation-and-sdks/SKILL.md), compatibility between versions in [api-contract-compatibility](../api-contract-compatibility/SKILL.md), usage limits in [rate-limiting-and-backpressure](../rate-limiting-and-backpressure/SKILL.md), plans and quotas in [subscription-entitlements-and-quotas](../subscription-entitlements-and-quotas/SKILL.md) and traffic entry in [api-gateway-and-edge-routing](../api-gateway-and-edge-routing/SKILL.md).

## Part 1 — Reading and planning

1. Define who the developers using the API are (partners, customers, community), what they want to build and how success will be measured (time to first successful call, active usage, retention).
2. Walk the journey as a new developer: find the documentation, create the account, get a key, make the first call, understand the errors, ask for help and move to production. Record where it stalls and how long it takes.
3. Define the access policy: authentication (keys, OAuth), minimal scopes, test and production environments, approval for sensitive data and terms of use, including what is prohibited and the consequences.
4. Define the plans: free, paid and by contract, with rate and volume limits, behavior on exceeding (a clear error, not a surprise block), usage-based billing when there is any and what each plan includes in support and service level.
5. Define the lifecycle: version policy, minimum notice period to deprecate, channel for communicating changes and how to migrate.

In **read-only mode**, deliver the findings about the existing API's experience in the format `Severity | Origin | Evidence | Applicability/State | Recommended action`, without changing the project.

## Part 2 — Implementation and validation

1. Build the portal with a quickstart that leads to the first call in minutes, a reference generated from the contract, runnable examples in common languages, a test environment (sandbox) with fictitious data and a status and changes page.
2. Automate onboarding: signup, scoped key generation and rotation, a usage and error dashboard per key and immediate revocation. Never show the full key after it is created and allow several keys per account.
3. Apply plans and limits at the gateway, return headers with consumption and the time until the quota renews, and warn by email when nearing the limit. Record usage per account for billing and analysis, per [subscription-entitlements-and-quotas](../subscription-entitlements-and-quotas/SKILL.md).
4. Offer proportional support: a question base, a contact channel, response time per plan and an issue-report template with the request's correlation identifier.
5. Communicate changes in advance: a deprecation notice with a date, warning headers in responses, a migration guide and tracking of who still uses the old version before turning it off.
6. Measure and improve: time to first call, error rate per route, most used routes, onboarding drop-off and developer satisfaction, and review the journey based on these data.

## Delivery

Deliver the journey map with the friction points, the portal and the quickstart, the access and plan policy, the key flow, the versioning and deprecation policy, the metrics tracked and the support plan.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To open the API to partners, publish a quickstart that leads to the first call in 10 minutes, offer a sandbox and scoped keys, apply per-plan limits with consumption headers and announce the deprecation of a version 12 months ahead.

## Related skills

- [rest-api-design](../rest-api-design/SKILL.md) for the technical design of routes and errors.
- [api-documentation-and-sdks](../api-documentation-and-sdks/SKILL.md) for documentation and clients generated from the contract.
- [subscription-entitlements-and-quotas](../subscription-entitlements-and-quotas/SKILL.md) for plans, quotas and usage metering.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
