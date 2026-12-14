---
name: desktop-end-to-end-testing
description: "Use when automating user journeys on an installed Windows, macOS, or Linux desktop app, or diagnosing flaky GUI tests involving focus, native file dialogs, multiple windows, or relaunch. Use para automatizar testes de ponta a ponta em apps desktop instalados no Windows, macOS ou Linux e diagnosticar testes instáveis de foco, diálogos nativos, múltiplas janelas ou reabertura."
---

# Desktop end-to-end testing

## Part 1 — Reading and planning

1. Identify the toolkit, package types, supported OS versions and architectures, test commands, and available graphical sessions. Trace the interactions that cross the application and OS boundary.
2. List critical journeys and observable assertions. Decide which steps require the installed app, such as file associations, native dialogs, window focus, shortcuts, and reopening persisted state.
3. Choose a driver that reaches every surface in the journey. Evaluate UI Automation on Windows, XCTest UI testing or Accessibility APIs on macOS, and AT-SPI on Linux. For Qt, verify that the selected driver reaches both app controls and system dialogs in the packaged build. Check support for the display server, sandbox, and required permissions.
4. Deliver a coverage matrix and findings for review-only requests. Use `Severity | Source | Evidence | Applicability/Status | Recommended action` and keep the project and CI in read-only mode.

## Part 2 — Implementation and validation

1. Install or unpack the artifact for the revision under test. Record its identity and run ID, OS, architecture, driver version, and interactive session type. Use a fresh user profile when feasible and isolated files and settings per test. Keep parallel tests in separate graphical sessions or serialize them on a shared session.
2. Select controls by stable accessibility identifiers, roles, or names. Bind actions to the expected window and dialog owner. Wait with a deadline for observable readiness and verify focus before sending shortcuts or text. Use a dedicated graphical session for behavior that needs real desktop input.
3. Run a journey across process boundaries. Exercise native open/save and cancel paths where relevant, then close and confirm the process exited. Relaunch with the same isolated profile and assert a unique value persisted through the actual user interaction. Check the result in the UI and on disk when the file format permits.
4. In CI, separate install, session readiness, execution, and evidence. Preserve the first failure and distinguish product, test, and infrastructure failures. Use diagnostic retries to reproduce the issue and fail the required check when a required test fails on its first attempt. If an OS or interaction is unsupported in CI, report the gap and record any manual result separately.
5. On failure, capture the active window and owner, screenshot, accessibility tree when available, app logs, and runner metadata using test data. Shut down spawned processes and remove per-run files and profiles after collecting evidence.

## Deliverables

Deliver tests, commands, the OS and artifact matrix, CI results, and coverage gaps. Use [Automated regression testing](../automated-regression-testing/SKILL.md) for merge checks. For changes to native UI behavior, use [Native desktop application development](../native-desktop-application-development/SKILL.md). In a partial installation, apply the equivalent minimum checks and record any pending work.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Launch a packaged Qt editor in a disposable profile. Use the Open shortcut, assert focus on the editor's native dialog, open a fixture, save a unique edit, exit, and relaunch. Check that the UI and file show the edit on each supported OS. If another window steals focus, capture the active window and accessibility tree before retrying for diagnosis.
