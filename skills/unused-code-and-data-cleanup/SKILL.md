---
name: unused-code-and-data-cleanup
description: Use when identifying unused code or data, removing confirmed dead code with regression tests, or preparing data archival or deletion for approval. Use também para auditar código morto e dados sem uso, remover código confirmado e planejar arquivamento ou exclusão.
---

# Unused code and data cleanup

Inventory candidates, identify remaining consumers, and deliver a report. Remove confirmed dead code within scope and prepare an archival or deletion plan for approval.

**Execution mode:** For reviews and audits, stay in read-only mode and deliver a diagnosis and prioritized plan. Enter implementation mode only when the request explicitly authorizes changes.

## 1. Investigate usage

- Define the revision, environments, modules, and sources of evidence. Inventory relevant symbols, routes, dependencies, flags, jobs, tables, columns, and storage objects. Collect sanitized metadata and counts.
- Cross-check static references against configuration, execution records, contracts, and external dependencies. Look for dynamic calls, reflection, plugin discovery, CLI usage, operational scripts, scheduled tasks, and consumers on older versions. For packages, check imports, build plugins, CI tools, and peer dependencies.
- Use [data-lineage-catalog](../data-lineage-catalog/SKILL.md) to trace data consumers and sources. Check pipelines, dashboards, audits, copies, and reprocessing. Assess telemetry coverage and time windows, including seasonal cycles, rare jobs, and environments with limited monitoring.
- Classify each candidate as in use, confirmed unused, or awaiting evidence. Leave cases open when reference or traffic evidence has insufficient coverage.

## 2. Remove confirmed dead code

- Make small, reversible changes. Remove the code and associated references while preserving behavior and public contracts. For published routes, events, or exports, use [api-contract-compatibility](../api-contract-compatibility/SKILL.md) as applicable. Plan deprecation if consumers remain.
- Update manifests and lockfiles with the project package manager when removing dependencies. For flags, verify configuration across environments and preserve expected behavior after removing the old path.
- Run builds, static analysis, and affected suites. Use [automated-regression-testing](../automated-regression-testing/SKILL.md) to verify relevant routes, jobs, and consumers. Record passed and pending checks.

## 3. Prepare data archival or deletion

- Confirm owners, data purpose, retention, contractual and legal restrictions, and recovery dependencies. Compare archival, disabling access, and deletion against project policy and purpose.
- Specify the environment, exact objects, filters or partitions, expected counts, dependencies, and cascading or replication effects. Define archive protection, retention, validation, and recovery. Use [backup-and-recovery](../backup-and-recovery/SKILL.md) to verify recoverable copies where applicable.
- Validate in read-only mode or rehearse in an isolated environment. Obtain explicit approval for the target, dataset, and operation before archiving active data or deleting anything. If authorized, recheck scope, follow the plan, and verify integrity and counts afterward.

## 4. Deliver

Report each candidate as `Severity | Origin | Evidence | Applicability/Status | Recommended action`, including revision or environment, coverage, and decision. List changed files, tests, rollback plan, and data operations prepared or executed.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If a table has received no queries for a month, check quarterly jobs, dashboards, and retention before proposing archival. If a private function has no static or dynamic references and affected tests pass after removal, record the diff and regression evidence.

In a partial installation, apply equivalent minimum checks and record out-of-scope or pending items.
