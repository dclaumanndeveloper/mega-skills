---
name: cross-browser-and-device-compatibility
description: "Use when defining or auditing browser and device support for a web application, including feature detection, polyfills, progressive enhancement, and compatibility testing. Use para definir ou auditar o suporte a navegadores e dispositivos de uma aplicação web: detecção de recursos, polyfills, melhoria progressiva e testes de compatibilidade."
---

# Cross-browser and device compatibility

This skill defines **which environments the application supports and how it degrades in each**. See [web-end-to-end-testing](../web-end-to-end-testing/SKILL.md) for browser journeys, [frontend-performance-optimization](../frontend-performance-optimization/SKILL.md) for performance, and [accessibility-audit-and-remediation](../accessibility-audit-and-remediation/SKILL.md) for accessibility.

## Part 1 — Reading and assessment

1. Identify the browsers and devices people use from traffic data and business requirements. Include older mobile OS versions, in-app browsers, and small or high-density screens. Record support tiers as fully supported, functional with degraded features, or unsupported.
2. Inspect build and target configuration such as `browserslist`, CSS and JavaScript features, browser APIs used without availability checks, and dependencies that require newer versions.
3. Compare each feature against the support policy using an up-to-date compatibility source. List gaps by environment and describe the user-visible effect.
4. Check behavior that varies by engine, including forms, mobile scrolling and viewports, date handling, local storage in private browsing, autoplay, and permissions.

In **read-only mode**, deliver a feature-by-environment matrix and findings using `Severity | Source | Evidence | Applicability/Status | Recommended action`. Leave the project untouched.

## Part 2 — Implementation and validation

1. Define the support policy and build targets in one versioned location. Configure the build to transpile and add prefixes only where needed.
2. Use progressive enhancement. Make content and the primary action work with basic HTML and CSS, then layer on modern features. Detect feature availability independently of browser identity. Provide a fallback or load a polyfill only where needed.
3. Fix task blockers first, then visual degradation. For each unsupported feature, choose a fallback, a polyfill, or removal and record the decision.
4. Test the minimum matrix on real browsers or a device testing service. Cover critical journeys, first load, and touch interactions. Use [web-end-to-end-testing](../web-end-to-end-testing/SKILL.md) to automate stable checks.
5. Add a CI check that fails when a new dependency or feature exceeds the support policy.

## Deliverables

Deliver the support policy, feature-by-environment matrix, fixes and rationale, test results by environment, and accepted limitations.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If checkout breaks in an in-app browser that lacks a payment API, detect the missing feature, offer a conventional form, test in that environment, and record support as “functional with degraded features.”

## Related skills

- [web-end-to-end-testing](../web-end-to-end-testing/SKILL.md) to automate journeys across browsers.
- [frontend-performance-optimization](../frontend-performance-optimization/SKILL.md) to assess the cost of polyfills and transpiled code.
- [accessibility-audit-and-remediation](../accessibility-audit-and-remediation/SKILL.md) to verify screen readers and keyboard navigation by environment.

In a partial installation, apply the equivalent minimum checks and record any pending work.
