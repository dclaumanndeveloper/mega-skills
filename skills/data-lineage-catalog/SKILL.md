---
name: data-lineage-catalog
description: "Use when mapping data lineage, assessing upstream or downstream impact, or building and refreshing a data catalog from project metadata (e.g. who uses this column or table, upstream and downstream impact, data catalog, document where data comes from). Use também para mapear linhagem de dados, analisar impacto e auditar ou atualizar catálogos de dados (p. ex.: quem usa esta coluna ou tabela, impacto a montante e a jusante, catálogo de dados, documentar a origem dos dados). Use for field-level impact analysis across pipelines and dashboards."
---

# Data lineage and catalog

Generate maps on demand and keep inventories up to date according to the scope. Show where the data comes from, how it is transformed and which assets consume it.

**Execution mode:** for review or audit requests, stay in read-only mode (no file edits, CI changes, deployments or environment changes) and deliver only a diagnosis and a prioritized plan. Move to implementation mode only when the request explicitly authorizes changes.

## 1. Inventory assets and sources

- Confirm the project, environment, asset or column of interest, direction of analysis and authorized access. Detect databases, pipelines, APIs, events, dashboards and AI models. Reuse the project's catalog or metadata standard when available.
- Use catalog metadata, dbt manifests, queries, pipeline definitions, contracts and authorized execution records. Protect credentials and personal data. Collect the identifiers, definitions and metadata needed, keeping data samples and sensitive parameters out of the catalog.
- Identify each asset by origin, environment and qualified name. Record type, known owner, description, version, source of evidence and date of the last observation.

## 2. Map dependencies and impact

- Record edges from source to consumer with the relationship type, transformation and evidence. For each edge, indicate whether it was observed at runtime, declared in configuration or inferred from code. Identify gaps caused by dynamic SQL, external code or unavailable access.
- Map down to column level when the evidence supports that level of detail. Preserve relationships verified only at the table or service level. Distinguish production from staging flows.
- For an on-demand request, walk the relevant dependencies and deliver a Mermaid graph or a navigable table. If there is a proposed change, list the consumers affected, the known owners and the relevant checks. Use [data-quality-validation](../data-quality-validation/SKILL.md) for quality rules and [api-contract-compatibility](../api-contract-compatibility/SKILL.md) for contracts.

## 3. Update the catalog automatically

- Configure a persistent, authorized runner, a frequency and a destination with appropriate access. Version the configuration. Use stable identifiers to update assets and links without duplication. Record the version, coverage and state of each collection.
- Preserve data from the last successful collection when a source is unavailable. Mark it as stale and record the reason. Mark an asset as removed only after confirming the removal in a complete collection or by equivalent evidence.
- Test the first collection, a change in a dependency and a partial failure. Verify that a rerun produces the same inventory and that the mechanism records failures or delays. If a runner or persistent credential is missing, deliver the configuration and identify what is missing to activate it.

## 4. Deliver

Include the map, inventory or impact report, environment, sources, revision, verified dependencies and gaps, reporting risks and inconsistencies in the minimal schema `Severity | Origin | Evidence | Applicability/State | Recommended action`. For the continuous catalog, state the frequency, the state of the last run and which sources were verified. In partial installations, if a referenced sibling skill is not installed locally, apply the equivalent minimal check and record what was left out of scope or pending instead of failing.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Before changing `orders.total`, follow the column to the pipeline that computes it, the API that publishes it and the dashboards that aggregate it. If a dashboard is tied to the table but there is no evidence it uses the column, record the dependency at table level and state the check that is missing before the change.

## Related skills

- [ml-model-lifecycle-and-registry](../ml-model-lifecycle-and-registry/SKILL.md) for the lineage of the data behind registered models.
- [data-product-ownership-and-data-mesh](../data-product-ownership-and-data-mesh/SKILL.md) to publish and govern data products.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
