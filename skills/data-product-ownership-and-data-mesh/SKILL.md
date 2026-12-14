---
name: data-product-ownership-and-data-mesh
description: "Use when treating datasets as products with owners, consumers, and quality commitments: data product definition, ownership by domain, service levels, discoverability, versioning, and federated governance (data mesh). Use ao tratar conjuntos de dados como produtos com donos, consumidores e compromissos de qualidade: definição de produto de dados, responsabilidade por domínio, níveis de serviço, descoberta, versionamento e governança federada (data mesh)."
---

# Data products and domain ownership

This skill defines **who owns a dataset and what they commit to providing consumers**. See [data-contract-design-and-validation](../data-contract-design-and-validation/SKILL.md) for producer-consumer contracts, [data-lineage-catalog](../data-lineage-catalog/SKILL.md) for lineage and cataloging, [analytics-semantic-layer](../analytics-semantic-layer/SKILL.md) for business metrics, [data-quality-validation](../data-quality-validation/SKILL.md) for quality, [analytics-data-access-governance](../analytics-data-access-governance/SKILL.md) for access, and [service-catalog-and-ownership](../service-catalog-and-ownership/SKILL.md) for service ownership.

## Part 1 — Review and planning

1. Inventory datasets shared by teams. Record producers, consumers, use cases, frequency, and who fixes incorrect data. Prioritize datasets with unclear ownership or many informal consumers.
2. Identify current problems, including tickets for incorrect or late data, duplicate tables, time spent finding and understanding data, and bottlenecks in the central data team.
3. Assess whether domain teams can operate pipelines and own quality, and which capabilities need a shared platform, such as storage, orchestration, cataloging, and observability.
4. Select a small initial set of products with active consumers and clear value.

In **read-only mode**, deliver ownership and usage findings as `Severity | Source | Evidence | Applicability/Status | Recommended action` without changing the project.

## Part 2 — Implementation and validation

1. Define each product's name, purpose, owner (person or team), known consumers, schema and field semantics, granularity, update cadence, and unsupported uses.
2. Establish service levels for freshness, completeness, accuracy, availability, and issue response. Measure them with automated checks per [data-quality-validation](../data-quality-validation/SKILL.md) and publish results alongside the product.
3. Publish to a searchable catalog with a description, owner, schema, examples, lineage, sensitivity classification, and access instructions per [data-lineage-catalog](../data-lineage-catalog/SKILL.md).
4. Version changes and notify consumers. Follow the normal process for compatible changes. For breaking changes, publish a new version, run both versions during a transition, and notify consumers per [data-contract-design-and-validation](../data-contract-design-and-validation/SKILL.md).
5. Apply common minimum standards for naming, classification, quality, security, and privacy through automation. Leave domain decisions to domain teams and avoid centralized approval for every decision.
6. Track active consumers, discovery time, incidents by product, and consumer satisfaction. Retire unused products with notice and a deadline.

## Deliverables

Deliver the prioritized inventory, product definitions with owner, schema, and service levels, catalog entries, version policy, automated governance standards, and usage and quality metrics.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For an orders table used by finance, marketing, and logistics, assign an owning team. Publish the schema and a commitment to refresh by 6 a.m., validate commitments daily, and notify consumers 30 days before a breaking change.

## Related skills

- [data-contract-design-and-validation](../data-contract-design-and-validation/SKILL.md) for technical contracts between producers and consumers.
- [data-lineage-catalog](../data-lineage-catalog/SKILL.md) for product cataloging and lineage.
- [service-catalog-and-ownership](../service-catalog-and-ownership/SKILL.md) for service and system ownership records.

In a partial installation, apply equivalent minimum checks and record pending items.
