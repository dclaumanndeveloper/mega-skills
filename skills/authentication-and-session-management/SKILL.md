---
name: authentication-and-session-management
description: "Use when auditing or implementing application login, account linking and unlinking, account recovery, SSO, MFA, passwordless login with WebAuthn/FIDO2 passkeys, or session lifecycle controls. Use ao diagnosticar ou implementar autenticação sem senha com passkeys, chaves de segurança FIDO2, vinculação e desvinculação de contas e gestão de sessões."
---

# Authentication and session management

## Part 1 — Reading and diagnosis

Map how each external provider identifies the holder and how the application links, unlinks and recovers accounts. Check email collisions, existing links and accounts with no alternative sign-in method.

For passwordless login, map the relying party ID (RP ID), trusted HTTPS origins per environment, supported browsers, synced passkeys and device-bound FIDO2 security keys. Define user verification and recovery requirements before enrollment.

1. Read the entry points, identity providers, middleware and session storage. Map login, registration, account linking, MFA, recovery, renewal and logout by client type and privilege.
2. Identify which controls apply to regular users, administrators and emergency accounts. Check idle expiry and maximum lifetime, revocation, token storage and behavior on password change, lost factor or account deactivation.
3. Verify the existing behavior from code, configuration and tests. Record findings with evidence, applicability, priority and an acceptance criterion. For audit requests, deliver the report and stop at this step.

In **read-only mode**, deliver the reviewed login, MFA, recovery and session flows in the format `Severity | Origin | Evidence | Applicability/State | Recommended action`, without changing the project.

## Part 2 — Implementation and testing

1. Reuse maintained providers and libraries. For SSO over OIDC, use Authorization Code with PKCE as appropriate for the client and validate issuer, audience, expiry, signature and the applicable correlation parameters. Restrict redirect URLs to the registered ones and link accounts by the provider's stable identity. Require re-authentication for sensitive linking.
2. Protect privileged accounts with phishing-resistant MFA where available. For passkeys, use a WebAuthn library and validate the single-use challenge, origin and RP ID. Plan factor enrollment, removal and recovery, with extra verification for sensitive changes.
3. In web applications with session cookies, use Secure, HttpOnly and a SameSite value compatible with the flow, with CSRF protection on state-changing operations. Renew the identifier after login or privilege elevation. Enforce lifetimes on the server and implement logout and revocation compatible with the session model and the provider.
4. If tokens are refreshed, use the provider's rotation mechanism and document the time until revocation takes effect. Protect recovery with single-use, short-lived verifiers, responses that preserve account privacy and attempt limits. Log relevant events without storing credentials, codes or tokens.
5. In an isolated environment, test login, MFA or passkeys, recovery, expiry, renewal, logout and revocation. Verify that expired or revoked sessions lose access within the defined time and that a provider outage does not grant access. Validate existing clients and a migration plan when the flow is in production.
6. Deliver the changes, the controls by account type, the test evidence and the provider's limitations. Document how to revoke sessions and recover administrative access.

### Account linking and unlinking

- Require recent local account reauthentication and explicit confirmation. Bind the transaction to the session, provider and action. For OpenID Connect validate the response with the provider library, including state, nonce, issuer and audience. Verify control of the external identity before linking.
- Enforce uniqueness of the issuer and subject pair (iss, sub) within the identity domain with a transactional constraint. Never merge accounts on email alone. If another account holds the identity, preserve both and route to verified recovery without disclosing the other holder.
- Before unlinking, verify another policy-approved sign-in method and protect the last credential against concurrent removals. Revoke integration tokens, end dependent sessions, notify the holder and log the action without secrets.
- Use simulated providers to test successful linking, matching emails with distinct subjects, competing claims to one identity, removal of the last method and recovery through the remaining method.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Passwordless authentication with passkeys

- **Registration.** Use a maintained WebAuthn library. Bind enrollment to a verified signup or recently reauthenticated account. Use a stable opaque user handle and request discoverable credentials for username-free login. Store the credential ID uniquely per RP, public key, account mapping and authenticator metadata needed by the library. Keep private keys and biometrics on the authenticator.
- **Verification.** For both ceremonies, generate a fresh random server challenge, bind it to the session and purpose, set a short expiry and consume it atomically on success. Verify ceremony type, challenge, exact allowed origin, RP ID hash, user presence and required user verification. For login, verify the assertion signature using the registered key, check credential ownership and any returned user handle, and rotate the session only after successful verification.
- **Lifecycle.** Support multiple credentials, labels and individual revocation. Require fresh verification for changes, notify the account owner and ensure a recovery path before removing the last factor. Apply the account's assurance requirements to recovery and review existing sessions after device loss. Handle cancellation and unavailable authenticators without silently weakening authentication.
- **Validation.** Use isolated test accounts and virtual authenticators for registration, passwordless sign-in, expired or reused challenges, wrong origin, account mismatch and revoked credentials. Verify that only one concurrent submission succeeds. Test loss of one device with a second credential and record actual browser, platform and physical key coverage.

### Example

If password recovery sends a link that never expires, set a short lifetime and single use, invalidate sessions when the password changes, and test the expired link, a reused link and a link for another account.

## Related skills

- [secrets-and-credential-management](../secrets-and-credential-management/SKILL.md) for integration credentials and rotation.
- [cybersecurity-review](../cybersecurity-review/SKILL.md) for the project's security review.

In a partial installation, apply the equivalent minimum checks and record what is pending.
