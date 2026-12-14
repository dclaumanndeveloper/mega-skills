---
name: service-catalog-and-ownership
description: "Use when creating a Git-based service catalog or integrating service ownership with Backstage. Use ao inventariar serviços e responsáveis e validar o catálogo no Git ou no Backstage."
---

# Service catalog and ownership

## Part 1 — Review and planning

1. Read repositories, deployment configuration, architecture documentation, and team records. Inventory services, applications, and resources with stable names, lifecycle stages, owning teams, and known dependencies.
2. Confirm ownership against organization-maintained sources. Record unconfirmed owners and discrepancies across catalog, deployment, and code. Locate runbooks, dashboards, and support channels.
3. Define the source of truth, required fields, reference format, and processes for creating, transferring, and retiring services. Decide how Backstage will consume descriptors if both formats coexist.
4. Deliver the inventory, gaps, and adoption plan. For audits, finish with the report.

## Part 2 — Implementation and validation

1. For a Git-based catalog, use versioned YAML descriptors with identifier, type, lifecycle, team, repository, and relationships. Link documentation, runbooks, dashboards, and support channels where available. Validate descriptors against a shared schema.
2. For Backstage, use descriptors supported by the installation, such as catalog-info.yaml. Model Component, System, API, Resource, and Group entities as needed. Check namespaces, owner references, and relationships in the processed catalog.
3. If both modes coexist, reuse compatible descriptors or generate a representation from the declared source. Configure Backstage ingestion through organization-approved mechanisms. Limit metadata to what the catalog audience may view.
4. Configure CI validation for schema, duplicate identifiers, and missing references. Check accessible links within environment permissions and record internal references whose availability could not be verified.
5. Validate a representative set including a new service, ownership transfer, removed dependency, and retired entity. For Backstage integrations, verify Git updates appear in the catalog.
6. Deliver descriptors, configuration, and evidence. Document how to add services, correct metadata, and track unresolved ownership.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Create one Git catalog descriptor per service with its owner and dependencies. Validate descriptor format in CI and verify each service has an owner.

## Related skills

- [architecture-documentation-and-decisions](../architecture-documentation-and-decisions/SKILL.md) to link diagrams and decisions to the catalog.
- [architecture-tests-and-module-boundaries](../architecture-tests-and-module-boundaries/SKILL.md) to verify relationships between modules and services.
- [developer-onboarding-and-knowledge-transfer](../developer-onboarding-and-knowledge-transfer/SKILL.md) to transfer system ownership.
- [data-product-ownership-and-data-mesh](../data-product-ownership-and-data-mesh/SKILL.md) for dataset ownership.

In a partial installation, apply equivalent minimum checks and record pending items.
