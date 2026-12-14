---
name: data-incident-response
description: "Use when published datasets contain incorrect, incomplete, duplicated, or stale data and downstream consumers may already be affected (e.g. bad or corrupted data reached production or customers, trace wrong records to the source, repair and reprocess). Use na resposta a incidentes de dados publicados (p. ex.: dados errados ou corrompidos em produção ou nos clientes, rastrear registros incorretos até a origem, reparar e reprocessar)."
---

# Data incident response

## Part 1 — Reading and diagnosis

1. Call the owner according to `incident-response`. Record the likely start, detection, versions and suspect periods. Identify the last trusted publication. Separate the initial hypothesis, the confirmed errors and the slices still without evidence.
2. Compare versions and results with the source at the same logical point. Use manifests, checkpoints, the transformation history and `data-lineage-catalog` to trace the error to dashboards, APIs, derived tables and exports. Distinguish what was published, what was actually consumed and what could not yet be verified.
3. Preserve evidence, versions and identifiers with restricted access. Estimate the impact per consumer, period and dependent decision. Define which outputs need to be suspended, flagged or fixed first and who can authorize the intervention. In read-only mode, deliver the diagnosis and the proposed mitigation.

## Part 2 — Implementation and validation

1. Contain the propagation with the authorized control of the smallest reach that protects the consumers. Block affected publications or distributions and flag incorrect outputs. When there is a trusted and suitable previous version, make it available with a note of the slice and the refresh. Preserve the data needed for the investigation.
2. Fix the cause and recompute the affected slices into an isolated output with `historical-data-backfill` when applicable. Compare keys, counts and measures with the correct source using `cross-system-data-reconciliation`. Verify that the fix does not remove valid updates and that unaffected periods remain consistent.
3. Publish the authorized revision and confirm the effective version in derived tables, dashboards, caches and controlled exports. Record the relationship between corrected and replaced versions. For reports already issued, identify what needs to be republished and route the communication to the authorized owner. Keep pending whatever cannot yet be confirmed at the consumer.
4. Resume publication after verifying the fix, delivery to the critical consumers and the normalization of the agreed indicators. Add regression checks through `data-quality-validation`. Record evidence, residual impact and actions with owners.

Deliver the timeline, the impact map, the corrected versions, the evidence at the destination and the state of reports and consumers still pending.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If a published table started having duplicate rows, notify the consumers, stop the publication, fix the load, republish from a trusted point and compare counts and sums with the source before returning to normal.
