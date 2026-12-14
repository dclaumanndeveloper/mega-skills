---
name: ui-microcopy-and-messaging
description: "Use when writing interface labels, error recovery messages, feedback, and confirmations for consequential actions. Use para escrever rótulos, mensagens de recuperação de erros, feedback e confirmações de ações com consequências."
---

# UI microcopy and messaging

## Part 1 — Review and planning

Inventory user tasks and the interface text that guides decisions. Map each message to its trigger, desired next action, audience, and actual system guarantee. Review terminology and risky ambiguity in errors, billing, and irreversible actions. In read-only mode, deliver findings and proposed copy without editing files.

## Part 2 — Implementation and validation

1. Use specific labels and action verbs. For errors, say what happened and provide the next available action. For confirmations, describe the affected object and consequence. For pending operations, label the state accurately and show success only once the result is confirmed. Keep diagnostic details out of user-facing copy.
2. Integrate copy into existing message catalogs with complete sentences, placeholders and context for translation. Associate errors with inputs and announce status changes through appropriate accessibility semantics. Preserve legal or financial wording that requires approval until its owner reviews changes.
3. Verify the copy in context, including narrow screens, long translations, keyboard and assistive technology, as well as error, retry and confirmation flows. Deliver the message inventory, changes, and validation evidence.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For canceling a subscription, specify the effective date, retain the user's option to go back, and show completion only after the server confirms it.

## Related skill

- [internationalization-and-localization](../internationalization-and-localization/SKILL.md)

In a partial installation, apply equivalent minimum checks and record pending items.
