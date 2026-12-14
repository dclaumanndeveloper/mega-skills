---
name: design-system-and-component-library
description: "Use when building a design system, consolidating existing interfaces, or maintaining a shared component library. Use ao criar ou consolidar um design system com tokens, componentes acessíveis e testes de regressão visual."
---

# Design systems and component libraries

## Part 1 — Reading and planning

1. Review stack, package structure, style conventions, and brand identity. In new projects, prioritize components from the first user journeys. For existing interfaces, inventory components, styles, variants, states, and consumers, including differences that need preservation.
2. Separate base tokens from semantic tokens and vary their mapping by theme. Honor system preference and explicit user choice. Define the token source and organize colors, typography, spacing, and other properties. Check contrast and responsiveness in each theme and avoid hard-coded component colors.
3. Document states, variants, keyboard behavior, focus management, and public contracts for priority components. Plan migration by workflow with compatibility, deprecation, and rollback criteria.
4. Deliver the inventory, decisions, adoption order, and acceptance criteria. For audits, stop after the report.

## Part 2 — Implementation and testing

1. Implement tokens in the stack's format and use semantic names in components. Reuse existing primitives where suitable. Verify contrast and legibility across supported themes and states.
2. Implement HTML semantics, focus styles, keyboard support, and planned states. Document APIs, variants, composition, and examples in the existing catalog or Storybook where appropriate.
3. For a new system, validate components in a real user journey before expanding. For consolidation, migrate by workflow and preserve consumer contracts with deprecation or temporary compatibility.
4. Test real component entry points for focus, keyboard, error and disabled states, responsive behavior, themes, and long content. Configure visual regression with stable fonts, viewport, and data. Review differences before accepting new baselines.
5. Deliver components, tokens, adoption examples, test results, and migration instructions. For distributed libraries, document versioning and breaking changes.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To consolidate three button implementations, define semantic color and spacing tokens, create one component with focus, disabled, and loading states, migrate one screen at a time, and verify keyboard and visual regression before removing old buttons.

## Related skills

- [frontend-design](../frontend-design/SKILL.md) for visual identity and composition.
- [accessibility-audit-and-remediation](../accessibility-audit-and-remediation/SKILL.md) for accessibility audits.
- [automated-regression-testing](../automated-regression-testing/SKILL.md) for CI checks.
- [microfrontend-architecture](../microfrontend-architecture/SKILL.md) for splitting interfaces into microfrontends.
- [ui-prototyping-and-design-handoff](../ui-prototyping-and-design-handoff/SKILL.md) for handoff using system components and variables.

In a partial installation, apply the equivalent minimum checks and record any pending work.
