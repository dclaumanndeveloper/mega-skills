---
name: entity-resolution-and-record-linkage
description: "Use when records across data sources lack a common reliable identifier or may represent duplicate entities. Use ao identificar correspondências entre registros de fontes diferentes e avaliar vínculos ambíguos."
---

# Cross-source entity resolution

## Part 1 — Review and diagnosis

1. Define the entity to identify, such as a person, account, or organization, and the purpose of linkage. Map access scope and identifiers by source, including unique, shared, recycled, and incomplete identifiers. Treat missing attributes as missing evidence.
2. Evaluate normalization and candidate pair generation while retaining authorized original values. Define match rules, contradictory evidence, and criteria for acceptance, rejection, and review. A shared contact detail such as a household phone number can suggest candidates without establishing individual identity.
3. Prepare a labeled sample of matches and nonmatches with ambiguous cases and missing data. Define the costs and acceptable limits for false links and missed matches. In read-only mode, deliver the diagnosis and proposal without changing links or source data.

## Part 2 — Implementation and validation

1. Link records using reliable identifiers when available and compare attributes for remaining cases. Use authorized attributes and preserve organizational boundaries. Record acceptance, rejection, and review decisions separately with reasons and rule versions. Before accepting transitive matches, check for conflicts across the full group.
2. Version the mapping from source identifiers to resolved entities. Keep enough evidence and provenance to undo links, restrict access, and minimize copies of personal data. Route ambiguous cases to authorized reviewers. Merging source records requires its own scope, authorization, and rollback plan.
3. Validate on a labeled sample independent of rule and threshold tuning. Measure precision, recall, false links, and missed matches. Include pairs lost during candidate generation, the review rate, and variation by source or attribute quality. Test conflicting identifiers, shared contacts, and reprocessing.
4. Compare the candidate mapping with the prior version before publishing it. Review groups that expanded or split and check downstream impact. Use `data-lineage-catalog` to record provenance and `cross-system-data-reconciliation` to compare values once a link is established.

Deliver the identity contract, rules and thresholds, versioned or proposed mapping, pending review cases, and validation metrics.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To link records from two systems without a shared identifier, compare normalized names, dates, and addresses. Classify pairs as confirmed, likely, or ambiguous and send ambiguous pairs for manual review.
