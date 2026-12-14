---
name: browser-security-headers
description: "Use when auditing or deploying browser security response policies such as CSP, frame restrictions, HSTS, and CORS. Use para revisar e implantar CSP, restrições de incorporação, HSTS e CORS na resposta entregue ao navegador."
---

# Browser security headers and policies

## Part 1 — Reading and diagnosis

1. Identify the layers that set headers, including application, proxy and CDN. Inspect the final response of HTML pages, APIs, redirects and errors. Compare values served with a cold and a warm cache and record overrides, duplicates and per-route differences.
2. Inventory the scripts, styles, fonts, workers, iframes and connections that are needed. Document which sites may embed the application and which origins need to read the API responses, including federated login and payments.
3. Confirm HTTPS coverage on the domain and subdomains and who is responsible for each. Identify dependencies on cached HTML before choosing a nonce-based CSP. Define pilot routes, critical flows, advancement criteria and rollback conditions.

In **read-only mode**, deliver the matrix `route | effective policy | legitimate dependency | proposed adjustment` and the findings in the format `Severity | Origin | Evidence | Applicability/State | Recommended action`.

## Part 2 — Implementation and validation

1. Introduce CSP with `Content-Security-Policy-Report-Only` when there is regression risk, preserving the existing blocking policy. Use specific origins and hashes for stable content, or cryptographically random nonces that are unique per response. If you use a nonce, ensure consistency between the HTML and the header and prevent a shared cache from reusing responses with the same nonce. Limit the volume and retention of reports and strip sensitive data before storing them.
2. Configure `frame-ancestors` per HTML response according to the authorized embedders. Evaluate `X-Content-Type-Options`, `Referrer-Policy` and `Permissions-Policy` according to the application's types and features. Serve HSTS over HTTPS after validating certificates and redirects. Start with a short duration. Extend the period and consider subdomains or preload only after checking coverage and rollback.
3. Configure CORS per route with the necessary origins, methods and headers. For responses with credentials, use a validated explicit origin. If the response varies by `Origin`, configure `Vary: Origin` or equivalent isolation on the CDN as well. Verify the preflight and keep authentication, authorization and CSRF protection per the flow.
4. Validate the response in the browser with harmless test pages and origins. Cover login, payment or embedding when they exist and confirm the expected behavior for resources, origins and frames outside the policy. Check redirects, errors, revalidation and CDN caching.
5. Turn on CSP blocking in the pilot after reviewing reports and legitimate flows. Watch for regressions before widening coverage. Document the CSP and cache rollback and consider the duration already stored in browsers when planning HSTS changes.

## Delivery

Deliver the versioned configurations, the per-route matrix, evidence from the browser tests and a rollout and rollback plan. Record browsers and flows still pending.

See `../authentication-and-session-management/SKILL.md` for sessions and `../secure-redundant-apis/SKILL.md` for API controls. In a partial installation, use the project's equivalent policies and tests.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a site without CSP, start in report mode, watch the real violations, adjust the policy, enable enforcement in stages and confirm in the final response delivered by the CDN that the headers reach the browser.
