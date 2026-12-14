---
name: ui-motion-and-transitions
description: "Use when designing and implementing interruptible UI motion, feedback transitions, and reduced-motion alternatives. Use para projetar e implementar movimentos de interface interrompíveis, transições de feedback e alternativas com movimento reduzido."
---

# UI motion and transitions

## Part 1 — Review and planning

Identify which transitions communicate changes in state, location, or feedback. Define triggers, stable start and end states, interruption rules, and a reduced-motion alternative. Check existing motion tokens and target device constraints. In read-only mode, deliver the motion specification without changing code.

## Part 2 — Implementation and validation

1. Use native CSS transitions or the project's animation tools. Reuse timing and easing tokens. Keep application state independent of animation completion and clean up effects when a route or component is removed. Prefer transforms and opacity where they fit, and profile interactions that trigger layout.
2. Respect prefers-reduced-motion and keep the meaning available through text or an immediate state change. Preserve keyboard focus and interaction during rapid input, opening, and closing. Hidden or exiting content must not leave unreachable or unintended focus targets.
3. Test reduced motion, fast repeated interactions, reversal midway, keyboard dismissal, and constrained device performance. Deliver transitions, reduced-motion behavior, measurements, and evidence.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Open and close a drawer rapidly and verify that Escape restores focus and reduced-motion users get the same usable final state.

## Related skill

- [accessibility-audit-and-remediation](../accessibility-audit-and-remediation/SKILL.md)

In a partial installation, apply equivalent minimum checks and record pending items.
