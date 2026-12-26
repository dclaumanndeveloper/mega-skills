---
name: native-desktop-application-development
description: "Use when building or reviewing native desktop applications with WPF, WinUI 3, SwiftUI/AppKit on macOS, or Qt Widgets/QML, including frozen windows, unsaved documents, and OS integrations. Use para desenvolver ou revisar apps desktop nativos com WPF, WinUI 3, SwiftUI/AppKit no macOS ou Qt Widgets/QML, incluindo travamentos de janela, documentos sem salvar e integrações com o sistema."
---

# Native desktop application development

For Python language development, typing and async use [python-development-and-typing](../python-development-and-typing/SKILL.md).

## Part 1 — Reading and assessment

1. Inspect project files, dependencies, build targets, and CI. Record the framework, supported OS versions and CPU architectures, critical journeys, and tooling needed for each target.
2. Map the application, window, and document lifecycles. Identify who owns UI state, where work runs, and what happens to unsaved data during close, quit, and interrupted operations.
3. For a new app, select the toolkit using required OS integrations, accessibility, deployment constraints, and team experience. Prove the riskiest integration in a small build for each supported platform before committing to the toolkit.
4. For review requests, use read-only mode. Deliver findings as `Severity | Source | Evidence | Applicability/Status | Recommended action` and record the platforms and journeys verified.

## Part 2 — Implementation

| Toolkit | Integration points |
| --- | --- |
| WPF / WinUI 3 | Use the dispatcher for UI updates and wire commands, window events, and UI Automation semantics through the toolkit. |
| SwiftUI / AppKit on macOS | Keep UI changes on the main actor. Use scenes or document groups and add AppKit adapters for native behavior when needed. |
| Qt Widgets / QML | Keep visual objects on the GUI thread. Use queued signals across thread boundaries and tie object ownership to the window or document lifecycle. |

- Implement one complete user journey first. Keep business logic testable outside the UI and put platform services behind clear boundaries where behavior differs.
- Run blocking work outside the UI thread. Give each operation a cancellation path, report progress when measurable, and ignore stale results after cancellation, document replacement, or window closure.
- Define what happens when an import, save, and close overlap. Preserve unsaved edits on save failure, stage imports before applying them, and use atomic replacement where supported for app-managed documents. Confirm completion before clearing dirty state.
- Use the toolkit's native dialogs, shortcuts, focus behavior, and accessibility APIs. Request only the access needed for file associations or other OS integrations.

## Validation and delivery

- Test the critical journey on every supported OS using the installable build. Include keyboard and screen reader checks, scaling, and relevant monitor, path, and locale differences.
- Exercise large inputs, cancel and retry, close during work, and failed saves. Verify that the interface remains responsive, late results cannot change closed or replaced documents, and the last saved version is preserved if writing fails.
- Deliver changes, build commands, and a matrix with OS, architecture, toolkit version, journey, and result. Record unavailable checks explicitly, including signed or packaged builds that could not be exercised.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

A Qt document editor freezes during imports and sometimes loses edits on close. Move parsing to a worker, apply validated results on the GUI thread only while the same document and operation are active, and define the save/discard/cancel behavior during import. On each supported OS, close during a large import, repeat with a failed save, and verify that no late result changes the document and the previous saved copy survives.

Use [Desktop local data and recovery](../desktop-local-data-and-recovery/SKILL.md) for embedded stores, file durability, and recovery. Use [Desktop accessibility auditing and remediation](../desktop-accessibility-audit-and-remediation/SKILL.md) for audits with keyboard and platform assistive technology. Use [Desktop application observability](../desktop-app-observability/SKILL.md) for production launch, hang, and crash diagnostics. Use [Native desktop release and distribution](../desktop-release-and-distribution/SKILL.md) for installer packaging, signing, and staged distribution. Use [Desktop E2E testing](../desktop-end-to-end-testing/SKILL.md) to automate journeys across the installed app and native desktop. For Electron, Tauri, and browser extensions, use [Desktop apps and browser extensions](../desktop-and-browser-extension-development/SKILL.md). In a partial installation, apply the equivalent minimum checks and record any pending work.
