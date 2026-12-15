---
name: frontend-design
description: "Use when creating a frontend from scratch or refining an existing interface that feels generic, visually repetitive, or disconnected from its users, content, and brand (e.g. UI looks generic, build a distinctive interface, polished responsive design, redesign a dashboard or landing page). Use também para criar ou refinar interfaces frontend com identidade visual, acessibilidade e responsividade (p. ex.: interface com cara genérica, criar uma interface marcante, design responsivo e profissional, redesenhar painel ou landing page). Use para melhorar o design de um site sem personalidade visual."
---

# Distinctive frontend design

Create or refine interfaces around the primary task, content, and product identity. Use them to guide composition, typography, density, color, and media.

## 1. Understand the interface

- Identify users, primary tasks, data scale and variation, screens, and the action that needs prominence on each screen. Use representative content, including long names, translations, and extreme volumes where relevant.
- For existing interfaces, walk through the flow and inventory actions, navigation, permissions, states, and feedback. Identify typography, tokens, imagery, icons, voice, and components that convey the brand. Reuse the visual system and components where they meet the task.
- For new interfaces, define typography, rhythm, contrast, density, and media treatment based on the product. Implement the main flow with representative content first and use its decisions to guide other screens.

## 2. Choose composition and content

| Need | Design decision |
| --- | --- |
| Compare records by shared attributes | Use a table when columns aid comparison. Prioritize fields on narrow screens. |
| Browse items with their own imagery or action | Use cards when each item needs a distinct visual unit. |
| Read a sequence, history, or action list | Use rows, grouping, and separators as appropriate to the density. |
| Distinguish a state that affects decisions | Use clear text and visual emphasis proportional to importance. |
| Explain a product, place, or process | Use relevant media when it adds information. |

- Establish hierarchy with position, alignment, spacing, and contrast. Review repeated cards, gradients, shadows, oversized corner radii, identical section patterns, and badges. Keep elements that communicate grouping, state, interaction, or identity.
- Use product vocabulary in headings and labels. Remove redundant subtitles, decorative markers, and generic promotional copy. Preserve necessary instructions, validation, and feedback.
- Prefer existing assets and use realistic imagery when it suits the content. Choose cropping, proportions, and alternative text based on the image's purpose.

## 3. Implement and verify

- Use the project's stack. Preserve navigation destinations, filters, sorting, permissions, and actions. Implement relevant loading, empty, error, and success states with recovery where possible.
- Verify semantics, labels, contrast, visible focus, keyboard order, and reduced-motion behavior. Support essential information conveyed by colors or icons with text.
- Verify the main flow in a browser at narrow and wide sizes with representative content. For refinements, compare the same screens and actions before and after. Check legibility, wrapping, overflow, states, and keyboard use. Report completed and pending checks.

## Deliverables

Deliver the interface, composition and visual identity decisions, responsive and accessibility checks, and unverified items.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To redesign a generic invoice dashboard with a responsive frontend, determine whether users mainly compare amounts and dates or open individual documents. If comparison dominates, place filters by a table with aligned amounts and clear overdue status. Preserve brand typography, voice, and colors. On narrow screens keep decisive fields visible and other details accessible. Verify opening invoices, filters, and loading, empty, and error states.

## Related skills

- [ui-prototyping-and-design-handoff](../ui-prototyping-and-design-handoff/SKILL.md) for moving from an idea to approved design.
- [interactive-data-tables-and-grids](../interactive-data-tables-and-grids/SKILL.md) Interactive data tables and grids.
- [complex-forms-and-multistep-flows](../complex-forms-and-multistep-flows/SKILL.md) Complex forms and multistep flows.
- [ui-motion-and-transitions](../ui-motion-and-transitions/SKILL.md) UI motion and transitions.
- [ui-microcopy-and-messaging](../ui-microcopy-and-messaging/SKILL.md) UI microcopy and messaging.
- [Web routing and navigation](../frontend-routing-and-navigation/SKILL.md)
- [Accessible drag and drop](../accessible-drag-and-drop/SKILL.md)
- [PWA installation and updates](../pwa-installation-and-updates/SKILL.md)
- [Rich text editor development](../rich-text-editor-development/SKILL.md)
- [Command palettes and keyboard shortcuts](../command-palette-and-keyboard-shortcuts/SKILL.md)
- [Browser print layouts](../browser-print-layouts/SKILL.md)
- [Accessible web media players](../accessible-web-media-player/SKILL.md)
- [Frontend file upload experience](../frontend-file-upload-experience/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record any pending work.
