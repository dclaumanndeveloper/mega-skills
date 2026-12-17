---
name: augmentative-and-alternative-communication
description: "Use when building augmentative and alternative communication (AAC) boards, visual schedules, speech output or Open Board Format files. Use para criar pranchas de Comunicação Aumentativa e Alternativa (CAA), agendas visuais, pictogramas ARASAAC, saída de voz e arquivos OBF."
---

# Augmentative and alternative communication (AAC)

## Part 1 — Analysis and planning

1. Consult the person about languages, vocabulary, current communication methods, preferences and everyday settings. Involve communication partners and professionals with their agreement. Preserve existing systems and avoid inferring abilities from diagnoses.
2. Identify motor, visual and cognitive access needs, familiar symbols, positioning, devices and connectivity. Confirm target size, spacing, contrast and selection method with the person. Plan a print alternative.
3. Combine core and personal vocabulary to initiate conversations, ask questions, comment, refuse, request help and repair misunderstandings. Preserve familiar positions and direct access to essential messages across categories.
4. Map `board | button ID | position | label | vocalization | symbol | action | destination`. Record photo and voice permissions. Protect names, routines and private messages in shared files and external services.

In **read-only mode**, preserve files and settings. Write only reports with `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Build an editable grid with stable IDs and clear labels. Support composing, undoing, clearing, speaking, stopping, going back and returning home. Keep communication available during visual schedules. Offer options to pause, change and complete activities.
2. Select symbols with the person. For [ARASAAC](https://arasaac.org/), check current asset licensing, attribution, commercial restrictions and share-alike terms. Record source, ID, creator, license and changes. Replace incompatible assets with authorized alternatives.
3. Configure speech synthesis in the chosen language and check pronunciation. Require specific authorization for voice cloning. Separate focus from activation to prevent accidental speech. If speech fails, keep the message visible and allow retry without losing the composition.
4. In HTML, use native buttons with accessible names and visible focus. Test touch and keyboard. For switches, adjust scanning order and timing. For compatible eye tracking, calibrate dwell, cancellation and pause using the actual device. Record untested methods.
5. Export PDF and PNG at intended size and interactive HTML as requested. For [Open Board Format](https://www.openboardformat.org/), generate one OBF per board with grid, buttons and media references. Use OBZ with a manifest and root board for linked sets. Validate IDs, positions, destinations and files. Reimport into the target app and verify speech, symbols and navigation.
6. With consent, invite the person to try tasks of their choice alongside an AAC professional. Observe accidental selections, effort, autonomy and error recovery. Respect refusals. Adjust and retest while keeping familiar buttons in place unless agreed otherwise. Mark individual suitability pending without human evaluation.

## Delivery

Deliver editable sources, available requested formats, credits, navigation map and results per device. Disclose conversion losses and pending checks. Do not replace an active board or publish data without authorization.
For full reviews or audits, generate a technical report in both `.md` and `.pdf` following project-review-router. If unavailable, render Markdown to PDF with summary, evidence, severity, actions and limitations. Verify both files.

### Example

In a class schedule, let the person select “I want a break,” correct the message and return to the activity without losing the current step.

## Related skills

- [plain-language-and-easy-read-production](../plain-language-and-easy-read-production/SKILL.md)
- [accessible-course-audit-and-remediation](../accessible-course-audit-and-remediation/SKILL.md)
- [accessibility-audit-and-remediation](../accessibility-audit-and-remediation/SKILL.md)
- [authorized-voice-cloning](../authorized-voice-cloning/SKILL.md)

In a partial installation, apply the equivalent minimum checks and record what is pending.
