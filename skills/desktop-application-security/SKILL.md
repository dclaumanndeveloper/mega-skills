---
name: desktop-application-security
description: "Use when securing native Windows, macOS or Linux desktop applications, including OS credential storage, per-user permissions, privileged helpers and local IPC. Use para proteger aplicativos desktop nativos, credenciais locais, permissões por usuário e comunicação entre processos no Windows, macOS ou Linux."
---

# Native desktop application security

## Part 1 — Reading and assessment

1. Identify the installed application, OS versions, package type, user profiles and trust boundaries between the UI, background services and privileged helpers. Record the minimum rights for each operation.
2. Map credentials and sensitive data across settings, temporary files, logs, diagnostics and backups. Inspect access policies using sanitized evidence. Check how account switching, sign-out and locked credential stores affect access.
3. Review platform capabilities, filesystem permissions and local IPC authorization for each component. Distinguish the operating system identity from the signed-in application account.
4. For review requests, work in read-only mode and deliver `Severity | Source | Evidence | Applicability/Status | Recommended action` by platform. Record unverified conditions.

## Part 2 — Implementation and validation

1. Run the UI as a standard user. Limit privileged helpers to specific operations, verify the caller through OS facilities and authorize each request against the current account and resource. Use explicit capabilities and deny unavailable operations safely.
2. Store credentials through an appropriate OS facility, such as Windows Credential Manager, macOS Keychain or Linux Secret Service. Scope entries by app and account. If the store is locked or unavailable, prompt for recovery or use a session-only flow. Prevent plaintext fallback and clear session references on sign-out.
3. For existing profiles, verify migration to the protected store before removing legacy copies. Make retries safe after interruption. Restrict local files to intended users and exclude sensitive values from diagnostics.
4. On disposable profiles with synthetic credentials, test normal use, account switching, denied access, locked storage, interrupted migration and restart. Confirm authorized workflows remain usable and that diagnostics contain no test secrets.

## Deliverables

Deliver the permission matrix, changes, evidence per OS, and pending checks. Use [Desktop release and distribution](../desktop-release-and-distribution/SKILL.md) for signing and [Desktop apps and extensions](../desktop-and-browser-extension-development/SKILL.md) for Electron and Tauri. In a partial installation perform equivalent checks and record gaps.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

A Qt app supports two accounts under one OS user. Store test credentials separately, switch accounts while the keyring is locked, and verify that the app requests authentication without reusing the previous session. Reopen after unlocking and confirm each account retrieves only its own entry.
