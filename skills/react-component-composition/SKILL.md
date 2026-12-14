---
name: react-component-composition
description: "Use when designing or refactoring reusable React component APIs with composition, slots, variants, or shared state. Use ao criar ou refatorar APIs de componentes React reutilizáveis."
---

# React component composition and reusable APIs

## Part 1 — Reading and diagnosis

1. Review React version, design system, tests, stories, and usage. For new components, map initial use cases. For refactors, inventory props, defaults, events, refs, styles, and supported states.
2. Find invalid combinations, implicit variants, and dependencies between state, presentation, and context. Document focus, keyboard, accessible names, and controlled or uncontrolled behavior.
3. Choose an API that fits real uses. Consider slots for replaceable regions, compound components for coordinated parts, and explicit variants for mutually exclusive states. Plan migration and acceptance criteria. For review requests, deliver the diagnosis and stop.

## Part 2 — Implementation and testing

1. Reuse existing primitives and conventions. Implement real use cases before expanding new APIs. Preserve existing contracts and migrate consumers gradually during refactors. Document breaking changes and deprecation timelines.
2. Model valid combinations with explicit types and states. Define state ownership and change notifications. Scope context to cooperating components and preserve framework rendering boundaries, including server and client where applicable.
3. Preserve semantics, focus, keyboard, events, and refs. For replaceable elements, define forwarding of props, events, and refs and validate supported elements.
4. Test through the public interface. Cover default and custom composition, variants, controlled and uncontrolled modes where offered, keyboard interaction, and focus return. For refactors, run representative existing consumer flows.
5. Deliver usage examples, test results, migration instructions, and unverified variants and environments.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Refactor a `Card` with 14 boolean props into compound parts such as `Card.Header` and `Card.Body` and explicit variants. Preserve focus and accessible names, migrate uses in stages, and test real use cases.

## Reference and related skills

- [Vercel Agent Skills — Composition Patterns](https://github.com/vercel-labs/agent-skills/tree/main/skills/composition-patterns) for React composition and state. This skill adds consumer diagnosis, migration, and interaction regression checks.
- [design-system-and-component-library](../design-system-and-component-library/SKILL.md) for shared UI patterns.
- [accessibility-audit-and-remediation](../accessibility-audit-and-remediation/SKILL.md) for accessibility review.
- [frontend-state-and-data-fetching](../frontend-state-and-data-fetching/SKILL.md) for component data and state.
- [typescript-strict-typing](../typescript-strict-typing/SKILL.md) for typing props and component APIs strictly.

In a partial installation, apply the equivalent minimum checks and record any pending work.
