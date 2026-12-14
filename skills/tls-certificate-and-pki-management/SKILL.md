---
name: tls-certificate-and-pki-management
description: "Use when auditing TLS certificates or automating certificate renewal, private CA rollover, trust bundles, and mTLS validation. Use para gerir certificados TLS, renovar cadeias de confiança e planejar trocas de autoridades certificadoras com mTLS."
---

# TLS certificate and certificate authority management

## Part 1 — Review and diagnosis

1. Map TLS connections and termination points, including gateways, proxies, load balancers, services, and internal connections. For mTLS, identify where each peer presents and validates certificates and how the identity maps to service permissions.
2. Inventory certificates, issuers, intermediates, trust anchors, names or identities, permitted uses, expiration dates, and owners. Record trust bundle sources and identify clients with pinning, older versions, or offline periods. Use public metadata and protect private keys.
3. Identify the issuer, renewal method, and reload mechanism for each component. Define renewal windows, alerts, and criteria for replacing or removing a certificate authority. Distinguish leaf renewal, planned CA rollover, and compromise response.

In **read-only mode**, deliver the matrix `Connection | Identity | Issuer | Verifier | Renewal method` and record findings as `Severity | Source | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Automate issuance and renewal through the available manager, using ACME for compatible services or private PKI for internal identities. Restrict issuance to authorized names, identities, and uses. Monitor expiration, renewal failures, and the certificate actually served at each termination point.
2. Replace a leaf certificate in staging and verify its key match without exposing the key, the complete chain, expected identity, client or server usage, and validity. Check reload per instance, new handshakes, and persistent or reused connections.
3. For planned CA rollover, distribute versioned bundles trusting both CAs to all verifiers before changing certificates. Verify propagation, including offline clients when they return. Migrate by cohort. For mTLS, test combinations of old and new client and server certificates.
4. Use test certificates to verify rejection of an incorrect identity, an untrusted chain, and an expired certificate. Validate revocation where supported. Monitor handshake errors and verify effective state before withdrawing old trust. Define rollback criteria that preserve verification and identity authorization.
5. Retire the old authority after verifying dependent certificates, clients, and sessions have migrated or drained. For CA compromise, follow the incident plan for containment and replacement, with explicit decisions on interruption and trust removal.

## Deliverables

Deliver the inventory, issuance and alert configuration, trust bundle versions, evidence by termination point, and rollout and rollback plans. Record pending clients and scenarios.

See `../cryptographic-key-lifecycle/SKILL.md` for managed keys and `../incident-response/SKILL.md` for containment. In a partial installation, use equivalent provider and project procedures.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To prevent expiration, inventory certificate dates, automate renewal with advance alerts, and rehearse private CA rollover in staging with mTLS between services.
