---
name: desktop-and-browser-extension-development
description: "Use when building or reviewing desktop apps (Electron, Tauri) or browser extensions (Manifest V3): process isolation, permissions, IPC, packaging, code signing, auto-update, and store submission. Use para desenvolver ou revisar apps desktop (Electron, Tauri) e extensões de navegador (Manifest V3): isolamento de processos, permissões, IPC, empacotamento, assinatura, atualização automática e publicação em lojas."
---

# Desktop apps and browser extensions

This skill covers **software installed on users' devices**, including desktop apps and browser extensions. See `../mobile-app-security/SKILL.md` and `../mobile-release-and-distribution/SKILL.md` for Android and iOS apps, `../plugin-extension-architecture/SKILL.md` for host application plugins, `../browser-security-headers/SKILL.md` for web response headers, and `../release-versioning-and-publishing/SKILL.md` for library publishing.

## Part 1 — Reading and assessment

1. Identify the framework, such as Electron or Tauri, supported operating systems and browsers, extension manifest version, distribution channel, and who manages updates.
2. Map the attack surface. Include main and UI processes, their bridge (IPC, `contextBridge`, or Tauri commands), remote content, custom protocols and deep links, access to files and system processes, and extension content scripts, service workers, and pages.
3. Review least privilege. Check context isolation, disabled Node integration for untrusted content, an allowlist for exposed commands, CSP, validation of data crossing IPC, and browser permissions requested only when needed. Prefer optional permissions and specific hosts over `<all_urls>`.
4. Review storage and secrets. Use the OS credential store for tokens, protect local data, and keep secrets out of inspectable packages. Check dependencies using `../sbom-and-artifact-provenance/SKILL.md`.
5. Review platform signing and notarization, update channels and integrity verification, rollback policy, and store requirements including privacy notices and justification for each permission.

In **read-only mode**, deliver findings using `Severity | Source | Evidence | Applicability/Status | Recommended action`. Leave code and publication state untouched.

## Part 2 — Implementation and validation

1. Apply context isolation, a minimal validated bridge, and restrictive CSP. Remove unnecessary permissions and hosts and block navigation or new windows for untrusted origins.
2. Configure reproducible packaging by OS, sign and notarize using keys stored outside the repository as described in `../secrets-and-credential-management/SKILL.md`, and verify signed updates on the client with a rollback plan.
3. Test the packaged app, including first launch, upgrades from a previous version, offline use, and multiple profiles. For extensions, verify service worker termination and restart and data migration across versions.
4. Verify that IPC rejects unauthorized callers, file handling enforces allowed paths, and URL and message validation reject unexpected inputs.
5. Prepare accurate permission descriptions, a privacy policy, release notes, and a testing channel before general release.

## Deliverables

Deliver findings, fixes, packaged test results, signing and update configuration with secrets omitted, and outstanding checks by OS or store.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If an Electron app loads remote pages and exposes the entire `ipcRenderer` to the UI, enable context isolation, expose only two validated channels through the bridge, restrict navigation to approved origins, and verify in the signed package that IPC denies unauthorized pages.

In a partial installation, apply the equivalent minimum checks and record any pending work.
