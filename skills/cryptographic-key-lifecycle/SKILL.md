---
name: cryptographic-key-lifecycle
description: "Use when inventorying, rotating, or retiring managed encryption keys while preserving access to retained data and backups. Use para inventariar, rotacionar e aposentar chaves de criptografia gerenciadas sem perder acesso ao histórico."
---

# Cryptographic key rotation with KMS

## Part 1 — Reading and diagnosis

1. Identify the KMS or HSM, the type and origin of the keys and the integrations that use them. Record identifiers, versions, aliases, environments, regions, owners and access policies. Use metadata and sanitized logs, without exporting key material.
2. Relate keys and versions to services, live data, replicas, snapshots, backups and recovery copies. Check retention, legal holds and who can restore the data at each destination.
3. Confirm the provider's guarantees for rotating material under the same key, switching key or alias and disabling. Determine how each service resolves the key on read. Distinguish rotation for new writes, rewrapping of data keys and re-encryption of the content.

In **read-only mode**, deliver the inventory, the dependency map and the test plan. Record findings as `Severity | Origin | Evidence | Applicability/State | Recommended action`.

## Part 2 — Implementation and validation

1. Separate the permissions to administer and to use keys. Restrict use to identities, resources and conditions compatible with the provider. Preserve the authorized recovery identity and enable auditing of use and changes.
2. Rehearse the rotation in staging with synthetic data produced before and after the change. Verify through the provider's documented mechanism that new writes use the expected key or material. Confirm that old reads, replicas and scheduled routines keep working.
3. Restore representative backups in an isolated environment. Cover each key or version still needed and the relevant account and region combinations. Verify the recovery identity's permissions, decryption and the integrity of the restored content.
4. If old data must be migrated, use supported operations, preserve identification metadata and cryptographic context, and track batches, failures and resumes. Rehearse the rollback keeping data written in both periods readable.
5. Retire a key only after confirming there are no retained dependencies and validating the restoration. When possible, prefer reversible disabling with monitoring before deletion. Treat destruction as an irreversible action that requires explicit authorization.

## Delivery

Deliver versioned configurations, evidence of reads, writes and restoration, a rollback plan and retirement criteria. Record dependencies and restorations still pending.

See `../secrets-and-credential-management/SKILL.md` for credentials and `../backup-and-recovery/SKILL.md` for restore flows. In a partial installation, use the provider's procedures and the project's equivalent rehearsals.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

When rotating a database's encryption key, keep the old key to read existing data and backups, write new data with the new key and test reading an old backup before retiring the previous one.

## Related skills

- [iot-and-embedded-systems](../iot-and-embedded-systems/SKILL.md) for per-device identity and keys in IoT fleets.
