---
name: dns-and-domain-security
description: "Use when auditing domain ownership, registrar protection, DNS delegation changes, or secure DNS migrations. Use para proteger domínios, registradores e zonas DNS e validar migrações e desativações."
---

# Domain protection and secure DNS management

## Part 1 — Reading and diagnosis

1. Inventory domains, registrars, administrative accounts, public and private zones, authorities, delegations, renewal dates and owners. Check recovery contacts, strong authentication, locks and the change trail where supported.
2. Compare the expected records with authoritative and recursive answers. Cover IPv4 and IPv6 addresses, aliases, wildcards, delegations, mail, domain validation and certificate issuance. Verify records with no active dependency by comparing against the authorized resource inventory.
3. Record positive and negative TTLs, cache dependencies, the DNSSEC chain and DS records at the parent domain where applicable. Identify the impact on web, mail and certificates. Prepare the window, advancement criteria and rollback.

In **read-only mode**, deliver the inventory and the matrix `name | record | expected destination | dependency | owner`. Record findings as `Severity | Origin | Evidence | Applicability/State | Recommended action`.

## Part 2 — Implementation and validation

1. Apply multi-factor authentication, minimal administrative access and alerts for expiry, delegation changes and contacts. Use transfer lock and, when available and suitable, registry lock. Confirm renewal and rehearse authorized recovery without exposing codes or credentials.
2. Export the zone and prepare the target configuration. Compare records and provider behaviors, including provider-specific aliases and negative answers. Query each new authority before changing the delegation. Adjust TTLs ahead of time, compatible with the values already published.
3. In signed zones, follow the providers' DNSSEC procedure to coordinate signatures, public keys and DS records. Consider the TTL of the DS and of the delegation at the parent domain. Validate the chain with validating resolvers before, during and after the switch. Pause if validation fails.
4. Rehearse migration and rollback in a test zone. Compare answers from authorities and from distinct resolvers. Validate legitimate web, mail and TLS flows where they exist. At the authorized switch, keep the old authority and destinations available for the period needed for caches to expire and for rollback.
5. Before releasing a decommissioned resource, remove or replace the related records and delegations and confirm the change in the applicable layers. Verify through the inventory and DNS queries, without trying to register or claim resources. Monitor for divergences after the change.

## Delivery

Deliver the inventory, the zone and delegation diff, evidence of resolution and DNSSEC validation, where applicable, and the rollback plan. Record dependencies and checks still pending.

See `../tls-certificate-and-pki-management/SKILL.md` for certificates and `../system-decommissioning/SKILL.md` for decommissioning. In a partial installation, use the equivalent procedures of the registrar and the DNS provider.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Before migrating the DNS zone to another provider, inventory all the records, replicate them at the new provider, confirm resolution before switching the delegation and enable the domain's transfer lock.
