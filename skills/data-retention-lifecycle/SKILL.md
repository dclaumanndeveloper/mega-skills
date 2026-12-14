---
name: data-retention-lifecycle
description: "Use when auditing data retention, proposing lifecycle policies, or implementing approved archival, anonymization, and deletion routines (e.g. delete or archive old data, retention policy, TTL, legal hold, erase personal data). Use também para auditar retenção de dados, propor políticas de ciclo de vida e implementar arquivamento, anonimização ou exclusão aprovada (p. ex.: apagar ou arquivar dados antigos, política de retenção, TTL, legal hold, eliminar dados pessoais)."
---

# Data retention and lifecycle

Audit the current retention or implement approved policies. Confirm with the owners the deadlines, the exceptions and the handling when each deadline expires.

**Execution mode:** for review or audit requests, stay in read-only mode (no file edits, CI changes, deployments or environment changes) and deliver only a diagnosis and a prioritized plan. Move to implementation mode only when the request explicitly authorizes changes.

## 1. Audit and propose

- Identify data categories, purpose, owner, environment, consumers and copies. Use [data-lineage-catalog](../data-lineage-catalog/SKILL.md) to map replicas, caches, indexes, exports, backups and vendors. Record sources and gaps without copying sensitive values.
- Compare declared policies with the configurations, routines and metrics available. For each category, propose a deadline or end condition, starting event, timezone, destination after expiry and owner. Record the origin of the legal, contractual and operational requirements. Route conflicting or unknown requirements to the policy owner.
- Include preservation obligations, with scope and release condition. Suspend irreversible actions when there is an active obligation or the preservation state is unavailable. Distinguish verifiable anonymization from pseudonymization.

## 2. Implement and simulate

- Version rules and routines. Choose a native mechanism or a persistent runner according to the project. Use minimal permissions and keep the destructive routine disabled until approval.
- Run a read-only simulation with the exact rule. Report the cutoff date, counts per category, exclusions for preservation, dependencies, cascades and the estimated effect. Rehearse in an isolated environment with synthetic data, including expiry at the boundary, active preservation, partial failure, retry and the arrival of new data.
- Confirm explicit approval for irreversible deletion or anonymization. Tie the approval to the rule version, the environment, the slice and the impact limit. An approval can cover recurring runs within those limits. Changes of scope require a new approval.
- Before each batch, revalidate the target and eligibility, including preservations added after the simulation. Use bounded batches, idempotent resumption, sanitized logs and stop on deviation. Verify that eligible records were handled and that protected records were preserved.

## 3. Handle copies and verify

- Confirm the effect on replicas, caches, indexes and exports. For copies that expire by the provider's policy, record the residual window and the access restrictions. Avoid reintroducing deleted data when restoring backups. Test the process in isolation with [backup-and-recovery](../backup-and-recovery/SKILL.md).
- Deliver the policy matrix, the prioritized findings, the simulation result, the approvals and the evidence per destination, reporting findings in the minimal schema `Severity | Origin | Evidence | Applicability/State | Recommended action`. For recurring routines, state the frequency, the alerts and the last confirmed run. Indicate what was prepared, what is awaiting approval and what is pending verification. In partial installations, if a referenced sibling skill is not installed locally, apply the equivalent minimal check and record what was left out of scope or pending instead of failing.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For logs with an approved deadline, simulate the selection by the defined timestamp and exclude from the selection the records covered by preservation. Confirm the rule and the count with the owner before activating the routine. Verify expiry in the copies and test restoring a backup in an isolated environment.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
