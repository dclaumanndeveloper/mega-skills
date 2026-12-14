---
name: backup-and-recovery
description: Use when configuring automatic backups for databases or Docker volumes, testing restores, measuring recovery objectives, or carrying out an authorized production recovery. Use também para auditar ou configurar backups, testar restauração, medir RTO/RPO e conduzir recuperação de dados.
---

# Backup and recovery

Detect the data that must be protected, automate copies, test recovery and use the restore evidence to decide whether the objectives were met.

**Execution mode:** for review or audit requests, stay in read-only mode (no file edits, CI changes, deployments or environment changes) and deliver only a diagnosis and a prioritized plan. Move to implementation mode only when the request explicitly authorizes changes.

## 1. Inventory data and dependencies

- Identify the environment, database, version, named volumes, bind mounts and external storage. Locate the source of truth, configuration, keys and dependencies needed to rebuild the service. Record the owners and the recovery time objective (RTO) and acceptable data loss (RPO).
- Choose a method consistent with the load. Use native tools for live databases. For volumes, coordinate snapshots or a write pause when necessary. If the database and files must match, define a coherent recovery point between them.
- When point-in-time recovery is needed, configure the chain of backups and transaction logs supported by the database. Verify continuity, retention and version compatibility.

## 2. Automate the backups

- Use a persistent, authorized runner. Configure frequency, retention, integrity verification, encryption and minimal access. Keep a copy in a separate failure domain, with protection against changes or deletion (immutable or disconnected copies, with backup credentials separate from production ones, to resist ransomware and compromised accounts) when available. Ensure access to the keys during recovery.
- Record the source, environment, tool and version, interval covered, checksum, storage and state. Monitor failures, the age of the last valid copy and gaps in the logs. Check the retention policy before deleting copies.
- Run and verify at least one copy when access exists. If the persistent runner is unavailable, deliver the configuration and state that the scheduling remains pending.

## 3. Test restoration

- Select a copy and restore it in an isolated environment with a compatible version and separate storage. Use a test network and credentials. Contain tasks that could send notifications or write to shared systems.
- Validate integrity, that the database opens, representative tables or files, permissions and a critical application flow. For point-in-time recovery, confirm that the state before the chosen instant is present and that later changes are left out.
- Measure the time from the start of recovery until the service passes the checks. Record the last data point recovered and the loss observed relative to the simulated incident. Compare the results with the RTO and RPO. Schedule recurring tests according to the project's policy.

## 4. Carry out an authorized real recovery

- Confirm with the owner the environment, the data, the recovery point, the expected interruption and the fallback plan before switching traffic or replacing data. Preserve the current state when possible. Suspend writes and consumers according to the plan to avoid divergence.
- Prefer restoring to a parallel target. Check the backup's origin, integrity and key. Verify the data, the application and dependent jobs before redirecting traffic. When there are writes after the chosen cutoff, use the authorized procedure to reconcile them. If validation fails, keep the incident open and follow the fallback plan.
- After the cutover, verify the critical flow, monitor errors and resume consumers and tasks in the defined order. Record the observed loss, duration, evidence, pending items and the version actually restored, reporting findings and gaps in the minimal schema `Severity | Origin | Evidence | Applicability/State | Recommended action`.

## Delivery

Deliver the protected inventory, the retention policy, the configured automation, the restore test result with measured times and the gaps that remain open.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If a migration affects the database and the uploads are on a Docker volume, first restore into an isolated database and volume from a coherent point. Validate a record together with its associated file. Redirect traffic only after validating the restored state and confirming authorization for the switch.

## Related skills

- [business-continuity-and-disaster-recovery-planning](../business-continuity-and-disaster-recovery-planning/SKILL.md) for the continuity plan and per-service objectives.
- [ransomware-readiness-and-response](../ransomware-readiness-and-response/SKILL.md) for immutable backups and restoration after ransomware.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
