---
name: ui-prototyping-and-design-handoff
description: "Use when moving from idea to interface design: wireframes, clickable prototypes, design review, and handing designs to engineering with specs, states, and assets. Use para ir da ideia ao desenho da interface: wireframes, protótipos clicáveis, revisão de design e entrega do design para a engenharia com especificações, estados e recursos."
---

# Interface prototyping and design handoff

This skill covers **the path from an idea to an approved design**. See [frontend-design](../frontend-design/SKILL.md) for visual identity and implementation, [design-system-and-component-library](../design-system-and-component-library/SKILL.md) for components, [usability-testing-and-ux-research](../usability-testing-and-ux-research/SKILL.md) for user testing, [accessibility-audit-and-remediation](../accessibility-audit-and-remediation/SKILL.md) for accessibility, and [frontend-state-and-data-fetching](../frontend-state-and-data-fetching/SKILL.md) for state and data fetching.

## Part 1 — Reading and planning

1. Define the problem, user task, audience, platform and device constraints, timeline, design system, and success criteria before designing.
2. Map entry points, primary and alternate paths, decisions, errors, and final states. List screens and their empty, loading, error, success, permission-denied, and high-volume states.
3. Choose fidelity based on the question. Use sketches or wireframes for structure, clickable prototypes for navigation, and high fidelity for visual and implementation validation.
4. Reuse existing components, spacing, typography, and colors and identify justified new components.

In **read-only mode**, deliver findings about existing design or handoff using `Severity | Source | Evidence | Applicability/Status | Recommended action` without changing the project.

## Part 2 — Implementation and validation

1. Start with low-fidelity wireframes. Review structure and flow with decision-makers and engineering before increasing fidelity. Use actual or realistic content.
2. Test a clickable prototype of the main flow with real participants using [usability-testing-and-ux-research](../usability-testing-and-ux-research/SKILL.md). Fix high-impact problems and repeat.
3. Design states for mobile, tablet, and desktop, including long strings, empty lists, validation errors, focus, and disabled controls. Check contrast, touch targets, and keyboard navigation at design time.
4. Review clarity, consistency, accessibility, and technical feasibility. Record decisions and rationale.
5. Prepare handoff with component names matching code, design variables for color, spacing, and typography, behavior and motion, responsive rules, final copy, and exported assets. Mark ready work.
6. Review the first implementation on real devices with engineering. Accept justified deviations and document them. Update designs when implementation exposes problems.

## Deliverables

Deliver flows and states, prototypes and test results, final designs with named components and variables, behavior and responsive specifications, assets, and accepted decisions and deviations.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Design checkout states, test a clickable prototype with five people, correct the address field that confused four, hand off design-system components, and review the implementation on a physical phone.

## Related skills

- [frontend-design](../frontend-design/SKILL.md) for visual identity and frontend implementation.
- [design-system-and-component-library](../design-system-and-component-library/SKILL.md) for components and variables.
- [usability-testing-and-ux-research](../usability-testing-and-ux-research/SKILL.md) for testing prototypes with people.

In a partial installation, apply the equivalent minimum checks and record any pending work.
