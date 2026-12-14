---
name: mobile-app-security
description: "Use when auditing or hardening Android and iOS apps for local data storage, transport trust, deep links, device integrity, and release binary protection. Use para auditar e proteger apps Android e iOS quanto a armazenamento local, confiança na rede, deep links, integridade do dispositivo e proteção do binário."
---

# Mobile application security

## Part 1 — Review and diagnosis

1. Identify platforms, minimum versions, frameworks (native, React Native, or Flutter), third-party SDKs, declared permissions, and data stored on device. Treat embedded secrets as public because users and potential attackers control the binary and device.
2. Review local storage for tokens, keys, caches, databases, logs, screenshots, system backups, and clipboard data. Check Keychain and Keystore usage, protection classes, plaintext sensitive data, and what persists across logout, account switching, and uninstall.
3. Review mandatory TLS, certificate validation, justified pinning and its rotation strategy, and sensitive data in URLs or logs. Inventory deep links, universal links, intents, custom schemes, WebViews, exported components, and extensions. Verify origin and parameter validation at each entry point.
4. Check embedded API secrets, debugging, shrinking and obfuscation, root or jailbreak detection, and integrity attestation. Treat device and binary controls as layers that increase attacker effort and enforce authorization on the server.

In **read-only mode**, deliver `Surface | Sensitive data or action | Existing control | Gap` and record findings as `Severity | Source | Evidence | Applicability/Status | Recommended action`. Mark checks requiring a physical device or signed build as pending verification.

## Part 2 — Implementation and validation

1. Store session secrets in Keychain or Keystore using the appropriate protection class. Keep sensitive data out of ordinary preferences, unprotected databases, logs, and backups. Clear credentials on logout and account switches. Remove privileged API keys from the app and mediate access through the backend.
2. Enforce TLS, disable cleartext traffic, and configure certificate trust for the framework. If pinning is warranted, pin public keys with at least one backup key and plan rotation and rollback to preserve availability during certificate changes.
3. Validate origins, schemes, and parameters for deep links, intents, and WebViews. Restrict exported components, disable unnecessary JavaScript and file access in WebViews, and require reauthentication before sensitive actions initiated by links.
4. Disable debugging in release builds. Apply appropriate code shrinking and obfuscation and protect signing keys using `../secrets-and-credential-management/SKILL.md`. Use attestation as a server-side risk signal and define graceful degradation when verification fails.
5. Validate on test devices and emulators with synthetic data and test accounts. Review storage after use, observe traffic with an authorized test proxy, and check rejection of invalid certificates and malformed links. Assess app behavior on a lab device with root or jailbreak and automate confirmed regression cases.

## Deliverables

Deliver the surface matrix, per-platform configuration, test evidence, and pin rotation and rollback plans. Record unverified versions, SDKs, and devices. Analyze third-party apps only when authorized.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For token-based login, confirm that iOS uses Keychain and Android uses Keystore and that system backups exclude tokens. Verify that malformed reset links and reuse of a token after logout are rejected.

See `../authentication-and-session-management/SKILL.md` for sessions and `../mobile-release-and-distribution/SKILL.md` for signing and distribution. Use `../mobile-end-to-end-testing/SKILL.md` to automate tests. In a partial installation, apply equivalent minimum checks and record pending items.

## Related skills

- [native-ios-android-development](../native-ios-android-development/SKILL.md) for native application development and architecture.
