---
name: enterprise-sso-and-user-provisioning
description: "Use when adding or reviewing enterprise SSO (SAML, OIDC) and automated user provisioning and deprovisioning (SCIM, just-in-time) for B2B customers. Use para adicionar ou revisar SSO corporativo (SAML, OIDC) e provisionamento e desligamento automáticos de usuários (SCIM, just-in-time) em clientes B2B."
---

# Enterprise SSO and user provisioning

This skill covers **identity federation for enterprise customers**. The product's own login, MFA and sessions live in `../authentication-and-session-management/SKILL.md`, isolation between customers in `../authorization-and-tenant-isolation/SKILL.md`, application consents in `../oauth-app-consent-governance/SKILL.md` and plans and limits in `../subscription-entitlements-and-quotas/SKILL.md`.

## Part 1 — Reading and diagnosis

1. Survey the context: supported identity providers (Entra ID, Okta, Google Workspace and others), protocols (SAML 2.0, OIDC), who configures (self-service or support), tenant model and how the email domain defines the customer.
2. Review SAML or OIDC validation: assertion or token signature, issuer, audience, expiry, `InResponseTo` or `nonce`, clock tolerance, protection against replay and against XML signature wrapping, and use of maintained libraries. Never accept an assertion without validating the signature against the customer's certificate.
3. Review identity binding: a stable key (for example, the provider's identifier, not just the email), what happens with repeated or changed emails, existing accounts, automatic creation (JIT) and role assignment from groups or attributes, without allowing self-elevation.
4. Review the lifecycle: provisioning and updates via SCIM, immediate deactivation of people leaving the company, revocation of sessions and tokens, emergency access (`break-glass`) and what happens if the customer's provider becomes unavailable or the certificate expires.
5. Review enforcement: mandatory SSO per domain, blocking local login for federated users, and isolation so that one customer cannot authenticate into another tenant.

In **read-only mode**, deliver the findings, in the format `Severity | Origin | Evidence | Applicability/State | Recommended action`, and the plan, without changing customer configurations.

## Part 2 — Implementation and validation

1. Reuse maintained libraries or an identity provider and configure per tenant: metadata, certificates with a monitored expiry date and mapping of attributes and groups to roles.
2. Implement full validation, binding by stable identifier, JIT creation with minimal roles and deactivation via SCIM with revocation of sessions and tokens.
3. Offer a testable configuration flow (connection test and mapping preview) and a controlled, audited emergency access procedure.
4. Test with real providers or emulators: a valid signed assertion, a tampered one, an expired one and one from another customer, a changed email, a user removed at the provider, a changed group, an expired certificate and provider unavailability.
5. Record federated login and provisioning events in `../security-audit-logging/SKILL.md`, without exposing assertions or secrets.

## Delivery

Deliver the findings, the per-tenant configuration (without secrets), the fixes, the test evidence and the onboarding, offboarding and emergency procedure. Record providers and scenarios not yet tested.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

When the customer removes an employee from the identity provider, SCIM deactivates the account, sessions and tokens are revoked within minutes and local login is blocked. Test that this user's old assertion no longer grants access.

## Related skills

- [secure-remote-access-and-zero-trust](../secure-remote-access-and-zero-trust/SKILL.md) for conditional access and privileged access.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
