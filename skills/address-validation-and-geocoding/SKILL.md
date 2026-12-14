---
name: address-validation-and-geocoding
description: "Use when normalizing, validating, or geocoding postal addresses with country rules, match confidence, and precision. Use para normalizar, validar ou geocodificar endereços com regras por país, confiança e precisão."
---

# Address validation and geocoding

## Part 1 — Review and planning

1. Identify supported countries, required address components, and acceptable result precision by use case. Define separate outcomes for syntactic validity, provider match, and coordinate precision. Confirm provider coverage, quotas, privacy, and storage terms.
2. Map representative missing, ambiguous, and unmatched addresses. Document what requires user confirmation or manual review. In read-only mode, deliver the data contract and validation plan.

## Part 2 — Implementation and validation

1. Normalize according to local addressing rules while preserving submitted values when authorized. Map provider results to a documented precision classification and retain provenance and validation date. Treat low-confidence, multiple, and approximate results according to policy.
2. Respect provider limits and approved caching. Keep raw addresses out of general logs. Handle timeouts and quotas distinctly from no match and protect manual corrections from automatic overwrite.
3. Test accents, unit numbers, local postal formats, ambiguous streets, provider outages and coordinates of known precision. Use the geospatial modeling skill for storage and querying. Deliver the normalization rules, provider mapping, evidence, and unresolved coverage.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Require a confirmed building-level match for delivery and route postcode-centroid results to review.

- [geospatial-data-modeling-and-queries](../geospatial-data-modeling-and-queries/SKILL.md)

In a partial installation, use equivalent checks and record pending items.
