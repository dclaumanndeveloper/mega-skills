---
name: post-quantum-api-security
description: Use when building a secure API, hardening an existing API, or planning post-quantum migration for TLS, signatures, or encryption key management. Use também para auditar ou reforçar segurança de APIs, TLS, assinaturas e criptografia pós-quântica.
---

# API security and post-quantum cryptography

Implement API security controls and assess post-quantum migration by component. Base decisions on risk, required protection lifetime, and verified infrastructure and consumer support.

**Execution mode:** For reviews and audits, stay in read-only mode and deliver findings and a prioritized plan. Implement changes only when explicitly authorized.

## 1. Identify scope and risk

- Identify the framework, runtime, libraries, clients, gateway, proxies, and key service. Map transport hops, TLS termination points, signatures, webhooks, databases, backups, and key encapsulation mechanisms. Record versions and owners without exposing secrets.
- For new APIs, define contracts, trust boundaries, and controls from the start. For existing APIs, verify current behavior and configuration, identify legacy consumers, and preserve contracts during migration.
- Prioritize confidential communications that must remain protected for years and signatures that need long-term verification.

## 2. Implement API controls

- Verify identity and tokens with the project's library. Enforce server-side authorization per operation, resource, and tenant. Validate payloads, limits, and formats. Use parameterized data access, resource limits, and errors that protect sensitive data.
- Protect client-to-gateway and gateway-to-service hops according to their trust boundaries. Accept forwarded headers only from trusted proxies and discard values supplied directly by clients. Verify certificates and identities on internal connections too.
- Use a documented authentication or signature protocol for webhooks. Verify integrity, origin, freshness, and identifier uniqueness before processing. Bind permitted keys and algorithms to the issuer and plan rotation with a bounded overlap.
- Store keys in a suitable KMS, HSM, or secrets service. Define permissions, rotation, revocation, and auditing. Keep sensitive data out of logs and metrics.

## 3. Apply post-quantum cryptography where supported

| Surface | Decision |
| --- | --- |
| TLS transport | Use a hybrid key exchange profile supported by the protocol and both peer versions and approved for the environment. Verify the negotiated group on each hop. Record certificate authentication separately from key exchange. |
| Signatures | Evaluate ML-DSA or SLH-DSA when the format, protocol, and all verifiers support them. Use documented profiles, including verification rules for transitions involving multiple signatures. |
| Stored data | Use authenticated encryption and key management. Evaluate asymmetric protection of data keys separately, including in backups. Use post-quantum mechanisms only in supported profiles. |

ML-KEM is a key encapsulation mechanism. ML-DSA and SLH-DSA are signature algorithms. Check current standards and vendor documentation. Use maintained libraries, supported configurations, and published protocols. Avoid custom primitives and improvised combinations.

## 4. Verify delivery and migration

- Test authentication, authorization, and tenant isolation locally. For webhooks, verify rejection of modified, expired, and repeated messages. Test rotation with old and new keys according to policy.
- In staging, verify TLS negotiation by hop, algorithms in actual use, client interoperability, and performance impact. Record checks blocked by unavailable access or support.
- Where legacy compatibility is necessary, limit the exception to authorized clients, measure usage and negotiation failures, set an expiration and removal criteria, and record rollback. If a profile is mandatory, fail connections that cannot negotiate it.
- Deliver changes and summarize controls, post-quantum coverage per hop or component, tests run, and pending work. Use `Severity | Source | Evidence | Applicability/Status | Recommended action` for findings. Record infrastructure dependencies where API code changes cannot reach the TLS termination point.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To plan migration, inventory TLS, signatures, and long-lived keys. Prioritize data that must remain confidential for years and test hybrid algorithm support in staging.

### References

- [NIST FIPS 203 — ML-KEM](https://csrc.nist.gov/pubs/fips/203/final)
- [NIST FIPS 204 — ML-DSA](https://csrc.nist.gov/pubs/fips/204/final)
- [NIST FIPS 205 — SLH-DSA](https://csrc.nist.gov/pubs/fips/205/final)
- [OWASP API Security](https://owasp.org/API-Security/)

## Related skills

- [post-quantum-microservices](../post-quantum-microservices/SKILL.md) for post-quantum cryptography between microservices.

In a partial installation, apply equivalent minimum checks and record pending items.
