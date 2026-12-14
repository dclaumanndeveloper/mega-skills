---
name: system-decommissioning
description: "Use when retiring an entire application, service, or platform after migration or end of life. Use ao desativar um sistema legado e verificar dependências, retenção e baixa dos recursos."
---

# Safe decommissioning of legacy systems

## Part 1 — Reading and assessment

1. Identify the system owner, cutoff date, and retirement scope. Inventory traffic, external consumers, recurring jobs, queues, service accounts, credentials, DNS, monitoring, and infrastructure. Mark shared resources and confirm their owners.
2. Cross-check telemetry against configuration, schedulers, and evidence from owners. Observe a window that covers relevant cycles such as month-end close, or rehearse rare dependencies. A short period without traffic leaves verification pending. Verify the replacement and how it handles work already started.
3. Identify data, copies, and records subject to retention or legal hold. Define ownership, access, retention period, and recovery after shutdown. Include decryption keys, formats, and tools required to read archives. Apply the policy using `data-retention-lifecycle`.
4. Sequence reversible and irreversible steps. Record evidence needed to close the rollback window, the impact of restarting the legacy system after new writes, and authorization for each step. In read-only mode, deliver the inventory and an assessment for each step.

## Part 2 — Implementation and validation

1. Rehearse decommissioning. When authorized, stop accepting new work and remove routes and schedules in reversible stages. Drain or reconcile queues and in-progress work. Retain observability to catch attempted use, consumer failures, and delayed effects.
2. Verify the replacement, rare workflows, and recovery of retained data. Use `backup-and-recovery` to test restores or reads with the permissions and keys that will remain available. If a dependency surfaces, pause and resume only after redirecting the consumer or verifying a rollback compatible with current state.
3. After confirming conditions for closing the rollback window, review resource removal and its impact on shared dependencies. With authorization for the specific operation, remove dedicated resources and revoke obsolete access. Preserve the access and keys required for retained archives. Use `infrastructure-as-code` for resources already managed as code.
4. Confirm that the legacy system receives no new work, the replacement remains healthy, and only authorized roles can access retained archives. Update the service catalog, operational documentation, and alerts. Record remaining active resources, rationale, owners, and next review dates.

Deliver the inventory with each resource's status, shutdown evidence, retention and recovery records, and outstanding work.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To retire a legacy system, verify that consumers have moved, migrate or archive data according to retention policy, notify affected owners, shut down in reversible stages, and remove resources last.
