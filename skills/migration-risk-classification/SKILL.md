---
name: migration-risk-classification
description: "Use when a database, application, infrastructure, or mixed migration needs classification before implementation or cutover. Use ao classificar migrações por tipo, impacto, risco e capacidade de reversão."
---

# Migration risk classification

## Part 1 — Review and diagnosis

1. Inventory changes and dependency order. Classify database steps as schema changes, transformations or backfills, or transfers between instances. For applications, identify contract, runtime, or persisted-state changes. For infrastructure, identify provisioning, in-place changes, replacement, or retirement. A migration can span all three areas.
2. Inspect available artifacts, including DDL, infrastructure plans, contracts, and running versions. Record scope, live dependencies, compatibility during coexistence, observable effects, and evidence for each change. Check database locks and volume, older workers and application clients, and infrastructure replacements, connectivity, and state.
3. Assess acceptable data loss and recovery time when applicable. Distinguish rerouting traffic, restoring data, reconciling accepted writes, and fixing forward. Identify irreversible steps and unknowns. In read-only mode, base the assessment on available evidence.

## Part 2 — Prepare and validate the assessment

1. Record one row per step with type, risk, impact, evidence, dependencies, reversibility, owner, and conditions for proceeding. Use **low** for limited impact and proven rollback, **moderate** for dependencies or manageable impact requiring mitigation, **high** for possible data loss, incompatibility, material downtime, or difficult recovery, and **undetermined** when evidence is insufficient. Record confirmed blockers even when other evidence is missing.
2. Classify the entire migration by its highest known risk and interactions between steps. Keep readiness separate from risk and avoid averaging risks. Block steps incompatible with an active consumer. Mark readiness pending when required evidence is missing and no blocker is confirmed.
3. Recommend a normal deploy, staged expand and contract, gradual migration, or maintenance window as appropriate. Validate assumptions in authorized plans and rehearsals covering coexistence, partial failure, and recovery after new writes. Record residual risk, stop criteria, and conditions for reclassification. Use `zero-downtime-schema-migrations` for schema changes, `database-migration` for data transfers, `incremental-legacy-modernization` for application modernization, and `infrastructure-as-code` for provisioning. Use the classification to inform planning and obtain execution authorization separately.
4. In a mixed migration that removes a column still used by a worker and replaces infrastructure, classify column removal as high risk and block it until the consumer is retired. Keep infrastructure recovery evidence pending until rehearsed. Reassess after splitting the migration and checking compatibility.

Deliver the matrix, readiness assessment, step order, evidence, and next tests. Use `release-readiness-review` to apply the assessment to a release decision.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a migration that removes one column and backfills another, classify removal as irreversible while old readers are active, backfill as reversible, and traffic cutover as reversible through routing. Recommend expanding, migrating, and then contracting, with a decision before each phase.
