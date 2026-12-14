---
name: desktop-accessibility-audit-and-remediation
description: "Use when auditing or fixing native desktop accessibility in Windows, macOS, or Linux apps, including lost keyboard focus, missing screen reader announcements, and inaccessible custom controls. Use ao auditar ou corrigir acessibilidade desktop nativa no Windows, macOS ou Linux, incluindo perda de foco, anúncios ausentes e controles personalizados inacessíveis."
---

# Desktop accessibility auditing and remediation

## Part 1 — Reading and audit

1. Identify the packaged build, toolkit, supported OS versions, critical journeys, and applicable accessibility requirements. Record the assistive technology, version, system settings, and combinations available for testing.
2. Run each critical journey with keyboard only, then with the platform screen reader. Inspect the accessibility tree and relevant events to explain discrepancies.

| Platform | Screen reader and accessibility interface |
| --- | --- |
| Windows | Narrator or NVDA, with UI Automation inspection. |
| macOS | VoiceOver, with Accessibility Inspector and the macOS accessibility tree. |
| Linux | Orca where supported, with AT-SPI inspection on the target desktop environment. |

3. Check keyboard order, visible focus, menus and shortcuts, dialog entry and exit, and transitions between windows. Confirm names, roles, values, states, and actions for standard and custom controls. Exercise validation messages, progress updates, and asynchronous changes. Check usability at supported text sizes, scale settings, and system contrast modes.
4. For review-only requests, deliver `Severity | Source | Evidence | Applicability/Status | Recommended action`. Include the exact platform, build, settings, steps, expected and observed behavior, and impact on the task. Keep the project in read-only mode.

## Part 2 — Remediation and verification

1. Prefer native controls and toolkit accessibility APIs. Expose the semantics and actions of custom controls through the framework's accessibility provider. Keep shortcuts, keyboard navigation, and accessible states synchronized with the visual interface.
2. Set initial focus when a dialog opens and restore it to the invoker after close. If the invoker no longer exists or cannot receive focus, select a logical fallback in the owning window. Test confirm, cancel, and asynchronous completion, including switching away and back.
3. Associate a persistent error message with its input. Notify assistive technology of meaningful changes and check that each new error is discoverable and announced without repetition or an unexpected focus jump. Exercise delayed responses after focus has moved or the dialog closed.
4. Add regression tests for observable focus, native accessibility properties, or events. Use [Desktop end-to-end testing](../desktop-end-to-end-testing/SKILL.md) for installed-build automation. Retest the real journey with the keyboard and screen reader on supported combinations and record unverified combinations separately.

## Deliverables

Deliver prioritized findings, fixes, and a matrix with OS, toolkit, assistive technology, journey, test method, and result. Scope any conformance claim to the applicable requirements and evidence. In a partial installation, apply equivalent minimum checks and record pending work.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

In a packaged Qt settings editor, open a dialog with the keyboard, submit invalid input, and verify the screen reader announces the error while keeping the field reachable. Cancel and verify focus returns to the invoking control. Repeat with that control removed and confirm focus lands on the next logical control in the parent window.
