---
name: visual-regression-testing
description: "Use when detecting visual regressions across full pages and user journeys with reproducible screenshots, reviewed baselines, and CI evidence. Use para detectar regressões visuais em páginas e jornadas com capturas reproduzíveis, referências aprovadas e evidências no CI."
---

# Visual regression testing

## Part 1 — Review and planning

1. Pick critical pages and journey checkpoints. Define representative viewports and relevant states, including loaded, empty, error, overlay, and expanded content. Record routes, test data, browser versions, themes, locales, and expected changes.
2. Define a baseline per relevant configuration and agree on who reviews intended differences. Set comparison thresholds against representative defects and document any narrowly scoped masks. Keep meaningful elements visible, including primary actions and status messages.
3. Reuse [web-end-to-end-testing](../web-end-to-end-testing/SKILL.md) for navigation and functional assertions. Use [design-system-and-component-library](../design-system-and-component-library/SKILL.md) for component-level snapshots. In a read-only review, deliver the coverage plan and gaps.

## Part 2 — Implement and validate

1. Capture from a pinned environment with synthetic fixtures, stable fonts, explicit locale and time zone, and controlled animations. Wait for observable readiness, including fonts and data, before capturing. Key references by scenario and configuration.
2. Compare CI results against approved references and attach baseline, current capture, and diff to failures with the affected scenario and viewport. Report missing references separately. Keep credentials and personal data out of captured artifacts.
3. Require review for baseline changes. Record why each change is intended and update only approved references. Investigate nondeterministic output before changing tolerance or masking content.
4. Verify a clean run and a deliberate layout regression in an isolated test change. Confirm the diff identifies the affected region and the configured check fails. Revert the test change and verify the suite passes without refreshing references.
5. Deliver covered journeys and states, capture and comparison configuration, CI evidence, baseline approval procedure, and known gaps.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Capture checkout before and after applying a test coupon at desktop and mobile widths. Verify that an overlapping purchase button triggers a diff and that an intentional redesign requires an approved reference update.

In a partial installation, use equivalent project checks and record pending work.
