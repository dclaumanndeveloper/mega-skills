---
name: data-contract-design-and-validation
description: "Use when a published dataset needs producer and consumer guarantees for schema, meaning, freshness, or compatible changes. Use ao definir, versionar ou validar contratos de dados."
---

# Data contracts between producers and consumers

## Part 1 — Reading and diagnosis

1. Identify the published dataset, the owner, the consumers and their critical uses. Map the publication channels, the observed schema, the granularity, the keys and the implicit guarantees. Use lineage and confirm with the consumers which properties their queries or pipelines rely on.
2. Specify types, nullability, allowed values, units, the meaning of fields, constraints and examples. Record the access scope, retention and purpose when applicable. Define the expected publication interval, how to measure lateness, the timezone or logical cutoff and the behavior for absence, partial publication and corrections.
3. Compare the candidate version with the existing one. Assess schema changes and semantic changes, such as switching from cents to whole units while keeping the type. Record the consumers affected, the coexistence plan and the conditions for retirement. In read-only mode, deliver the proposed contract and an impact opinion.

## Part 2 — Implementation and validation

1. Version the contract close to the producer and tie the revision to the published version. Use the format already in the stack and keep verifiable the properties that can be automated. For breaking changes, preserve the guarantees of the previous channel during the transition and provide an explicitly versioned path for the migrated consumer.
2. Validate schema compatibility in CI and use representative examples to test meaning, granularity and units. Run queries or transformations of representative consumers against test data. Verify field removal, a preserved type with a changed unit, a duplicate key and an incomplete batch.
3. Apply at runtime the checks that depend on the published data. Measure freshness against the agreed reference and record lateness, partial data and the last valid version as distinct states. Configure the behavior according to the contract, such as blocking the invalid publication or signaling lateness to consumers. Use `data-quality-validation` to implement the recurring controls.
4. Rehearse the transition with consumers of different versions. Confirm that an old consumer does not silently receive the new unit and that the updated consumer reads the intended version. After the change, verify the effective contract and the lateness on the real path. Use `event-schema-evolution` when the change involves published events and `data-lineage-catalog` to record dependencies.

Deliver the versioned contract, the consumer map, the compatibility results and the publication and retirement strategy.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For the orders table consumed by finance and marketing, publish the contract with types, nullability, the value unit in cents and a daily update by 6 a.m., validate each publication against it and treat the change from cents to whole currency units as breaking, with a coexistence period.

## Related skills

- [data-product-ownership-and-data-mesh](../data-product-ownership-and-data-mesh/SKILL.md) for owners and service levels of data products.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
