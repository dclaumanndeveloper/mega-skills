---
name: complex-forms-and-multistep-flows
description: "Use when implementing branching forms with repeatable fields, saved drafts, and cross-step validation. Use para implementar formulários condicionais com campos repetíveis, rascunhos e validação entre etapas."
---

# Complex forms and multistep flows

## Part 1 — Review and planning

Map the steps, conditional branches, field ownership, validation rules, and final side effects. Define what persists across refresh and back navigation, where drafts live, how long they last, and what happens when an answer invalidates a downstream step. In read-only mode, deliver the flow and validation contract without changing code.

## Part 2 — Implementation and validation

1. Track repeatable rows with stable IDs and validate field, step, and cross-step rules. Keep final validation on the server. Reevaluate downstream answers when an upstream choice changes and clear or retain them according to explicit business rules. Move focus to the error summary or relevant field and preserve valid input.
2. If drafts are required, scope them to the authorized owner and schema revision. Revalidate on resume, handle concurrent drafts and old schemas, and minimize stored sensitive data. Guard final submission against duplicate effects and reconcile uncertain responses before retrying.
3. Test back and forward navigation, reload, removed rows, expired drafts, stale versions, partial failure, and repeated submission. Deliver the implementation, draft and validation rules, and test evidence.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

In a quote wizard, change delivery to pickup after filling an address and verify that obsolete shipping fields do not affect the submitted quote.

## Related skill

- [frontend-state-and-data-fetching](../frontend-state-and-data-fetching/SKILL.md)

In a partial installation, apply equivalent minimum checks and record pending items.
