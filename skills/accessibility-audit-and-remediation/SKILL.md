---
name: accessibility-audit-and-remediation
description: Use when auditing web accessibility against WCAG 2.2 AA, fixing accessibility barriers, or adding accessibility regression tests. Use também para auditoria e correção de acessibilidade WCAG, navegação por teclado e testes de regressão.
---

# Digital accessibility auditing and remediation

Use WCAG 2.2 levels A and AA unless the project specifies another standard. Audit real user journeys, prioritize barriers, and fix issues within scope.

**Execution mode.** For review or audit requests, work in read-only mode. Deliver findings and a prioritized plan. Change files, CI, deployments, or the environment only when the request explicitly authorizes implementation.

To audit and fix image alternatives in bulk by usage context, use [image-alt-text-audit-and-generation](../image-alt-text-audit-and-generation/SKILL.md).

## 1. Define the scope

- Confirm the revision, routes, shared components, critical tasks, and states such as loading, error, and confirmation. Identify the available browsers, viewport sizes, and assistive technologies. Use test data for authenticated journeys.
- Record tested combinations and limitations. Test steps end to end when a barrier could prevent task completion.

## 2. Audit and report

- Reuse the project's test suite or a tool such as axe-core to find issues that can be checked automatically. Supplement automation with manual testing. Record unavailable checks, such as screen reader testing when the tool is unavailable. A clean scan covers only the rules run.
- Navigate the interface by keyboard. Check focus order, visibility, obscured focus, dialogs, focus restoration, and ways to leave components. Verify names, roles, states, labels, errors, and dynamic announcements with a screen reader when available.
- Check contrast, information conveyed by color, zoom and reflow, text alternatives, interaction targets, and alternatives to dragging where applicable. For forms, verify instructions, errors, and input correction throughout the journey.
- For each finding, record the route and state, WCAG criterion, steps, expected and observed results, impact, evidence, and proposed fix. Prioritize by affected task, severity, and frequency.

## 3. Fix barriers and prevent regressions

- Fix issues at their source, prioritizing shared components and native HTML controls. Use ARIA when needed to communicate semantics or state. Preserve existing flows, data, and contracts.
- Rerun the journey and applicable manual checks after the fix. Add targeted tests for observable behavior such as keyboard navigation, focus restoration, accessible names, and error messages. Reuse [automated-regression-testing](../automated-regression-testing/SKILL.md) to integrate checks when requested.
- When required, publish an accessibility statement with the standard and version, scope, assessment method, conformance by criterion, known limitations, assessment date, and a channel for reporting barriers. Update it after each assessment. Record the criteria that passed, failed, were inapplicable, or were unverified. Limit conformance conclusions to the pages, processes, and criteria evaluated.

## Deliverables

Deliver the prioritized report, implemented changes, test results, evidence, and pending work. Use `Severity | Source | Evidence | Applicability/Status | Recommended action` for findings and state how each fix was verified. In a partial installation, apply an equivalent minimum check for any unavailable related skill and record what is pending or out of scope.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

In a checkout, submit a form containing an error using only the keyboard. Verify that the user can find and correct the field, that its error is associated with it, and that the screen reader announces the information where applicable. Fix the component and also test order confirmation.

[WCAG 2.2](https://www.w3.org/TR/WCAG22/)

## Related skills

- [mobile-accessibility](../mobile-accessibility/SKILL.md) for auditing mobile app accessibility.
- [usability-testing-and-ux-research](../usability-testing-and-ux-research/SKILL.md) to include assistive technology users in usability tests.

In a partial installation, apply the equivalent minimum checks and record any pending work.
