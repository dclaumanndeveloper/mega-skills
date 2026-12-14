---
name: reference-data-management
description: "Use when shared reference codes or lookup tables need ownership, versioned mappings, historical interpretation, or coordinated rollout. Use para governar códigos e tabelas de referência compartilhados, versionar mapeamentos e preservar a interpretação histórica."
---

# Shared reference data management

## Part 1 — Reading and assessment

1. Inventory code lists and classifications shared across databases, APIs, files, and reports. Identify the authoritative source, owner, consumers, published versions, and values hard-coded in each system.
2. Record the stable identifier, system-specific code, description, meaning, status, and effective period. Look for reused codes, synonyms, gaps, and conflicting meanings. Decide whether each consumer resolves a value by published version, business date, or both.
3. Classify renames, additions, deactivations, mergers, and splits. Map impacts on new writes, historical reads, and reports. Define how to handle unknown, expired, or ambiguous codes and when to send them for review.

In **read-only mode**, deliver the inventory, consumer matrix, and rollout plan. Record findings using `Severity | Source | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Publish immutable versions of each list and mapping with effective dates, provenance, owner, and rationale. Retain versions needed for replay and keep retired codes available for historical reads. Assign a new identifier when meaning changes and preserve how already used codes are interpreted.
2. Version mappings by source, destination, context, and effective period. When a category splits, require enough information to select the destination. If context is insufficient, retain the source code and flag the record for review. Label reporting-only allocation rules and verify that totals are preserved.
3. Publish versions side by side and rehearse coexistence of old and new producers and consumers. Include the version in integrations or pin it in the contract and batch manifest. Define how readers handle new values and how caches pin or invalidate versions. Enable new writes after confirming affected reader compatibility.
4. Verify uniqueness and referential integrity, conflicting intervals, retired codes, late-arriving data, and ambiguous mappings. Compare reports with the original version and rehearse rolling back routing while preserving the meaning of stored values. Monitor rejections and use by version before retiring backward compatibility.

## Deliverables and limits

Deliver the versioned source, mappings, change history, compatibility matrix, test evidence, and rollout and rollback procedures.

See `../data-contract-design-and-validation/SKILL.md` for cross-system guarantees and `../temporal-data-modeling/SKILL.md` for effective dates and retroactive corrections. In a partial installation, use the project's available contracts and history mechanisms.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

When changing a status code table, version the mapping, preserve the interpretation of historical records, and coordinate publication across all systems that use the codes.
