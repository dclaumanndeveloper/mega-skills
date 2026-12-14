---
name: temporal-data-modeling
description: "Use when facts have business validity periods and historical queries must account for when a fact or correction was recorded. Use ao modelar vigência, histórico bitemporal ou correções retroativas."
---

# Temporal data modeling

## Part 1 — Reading and assessment

1. Identify the entities and historical questions. Distinguish when a fact applies in the business from when the system learned it. Use valid time alone when historical queries do not need past knowledge. Use both axes when reproducing decisions, quotes, or reports that predate a correction.
2. Define the fact key, granularity, time zone for business dates, and authoritative source of the recorded timestamp. Document interval boundaries, permitted gaps, and overlap rules. When only one value may apply per key, enforce uniqueness for each combination of valid and recorded time.
3. Inventory available history and identify the earliest point that can be queried reliably. Document retroactive corrections, deletions, retention, and queries that must reflect the original knowledge. In read-only mode, deliver the model and validation cases.

## Part 2 — Implementation and validation

1. Model valid-time intervals and, when required, recorded-time intervals. Declare boundary conventions such as inclusive start and exclusive end. Reuse the database's temporal support when it meets the requirements. Protect invariants through constraints or serialization within the write transaction.
2. For retroactive corrections, close the previous version on the recorded-time axis and write corrected and necessary unchanged segments in the same transaction. Preserve links between revisions. On concurrent conflict, reread versions and reevaluate the correction. Assign recorded timestamps to imported history only when supported by evidence.
3. Expose queries with explicit validity date and recorded-time cutoff. To reproduce a report, retain both parameters and revisions of other sources or rules that affect the result. A price correction recorded in March can change the current view of February while preserving the price visible to a report issued in February.
4. Test boundaries, gaps, open intervals, partial corrections, concurrent writes, and queries before and after a correction was recorded. Verify that the original report is reproducible when its dependencies are available. Measure query cost and history growth. Use `database-modeling` for the general schema and `read-models-and-projections` when queries need materialization.

Deliver the model, write and query contracts, covered period, and evidence of retroactive correction and historical reproduction.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a price table, store when a price applies and when it was recorded. This answers “What price applied on March 10, based on what we knew on March 15?” and lets a retroactive correction create a new version while preserving the previous one.

## Related skills

- [time-series-data-modeling](../time-series-data-modeling/SKILL.md) for modeling time series.
- [reference-data-management](../reference-data-management/SKILL.md) for reference data with effective periods.
- [date-time-and-timezone-handling](../date-time-and-timezone-handling/SKILL.md) for time zones and wall-clock time.

In a partial installation, apply the equivalent minimum checks and record any pending work.
