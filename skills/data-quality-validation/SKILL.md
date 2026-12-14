---
name: data-quality-validation
description: Use when diagnosing data quality issues on demand or setting up recurring checks and alerts for databases, files, and data pipelines. Use também para auditar qualidade de dados ou configurar checagens e alertas contínuos em bancos e pipelines.
---

# Data quality

Verify that the data meets the business rules. Deliver an on-demand diagnosis or implement continuous checks according to the requested scope.

**Execution mode:** for review or audit requests, stay in read-only mode (no file edits, CI changes, deployments or environment changes) and deliver only a diagnosis and a prioritized plan. Move to implementation mode only when the request explicitly authorizes changes.

## 1. Identify sources and define rules

- Confirm the environment, sources, consumers, owner and update flow. Detect the stack and reuse the queries, dbt tests or validation mechanism already adopted. Start with read access and protect credentials and personal data.
- Define each rule with the data covered, key or partition, threshold, severity and exception handling. Cover completeness, uniqueness, references, valid ranges, business rules and freshness according to the domain.
- For incremental data, distinguish event time, ingestion time and the expected deadline. Record tolerance for late data, timezone, handling of reprocessing and behavior for partial or missing batches. Check that the evaluated window represents a completed batch.

## 2. Diagnose on demand

- Run the rules on the requested slice. Use bounded queries or per-partition processing when the volume requires it. State when results come from sampling.
- For each rule, report the state, the denominator, the number of violations and sanitized evidence. Distinguish a confirmed violation, the absence of expected data and a failure to run the test. Identify the likely origin and recommend next steps based on the evidence.
- For validation after a transfer, also use [database-migration](../database-migration/SKILL.md) to reconcile source and target at the same logical point.

## 3. Configure checks and alerts

- Version the rules, tests and configuration. Use a persistent, authorized runner and schedule the check after the load completes or at the agreed time. Use stable identifiers per rule, source and window so that reprocessing does not duplicate results.
- Configure alerts through the authorized channel with severity, window, count, threshold, owner and a triage procedure. Group repeated failures, signal recovery and monitor missing or incomplete runs. Reuse [incident-monitoring-setup](../incident-monitoring-setup/SKILL.md) when applicable.
- Test valid data, violations, delay, a missing batch and recovery with synthetic data or an authorized environment. Confirm the trigger and delivery on an authorized test channel. If a runner or integration is missing, deliver the configuration and identify the activation still pending.

## 4. Deliver

Include the scope, rules, results, priorities and known owners, reporting violations in the minimal schema `Severity | Origin | Evidence | Applicability/State | Recommended action`. For continuous checks, state the frequency, the last confirmed run and the status of the alerts. Record data fixes as separate actions according to authorization. In partial installations, if a referenced sibling skill is not installed locally, apply the equivalent minimal check and record what was left out of scope or pending instead of failing.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

After the orders load, check that each order points to a valid customer and that the total matches the items under the discount and rounding rules. Wait for the customer and item loads to complete before evaluating the partition. Test a broken reference and verify that the alert reports the affected partition and the owner without exposing customer data.

## Related skills

- [data-incident-response](../data-incident-response/SKILL.md) to respond to incorrectly published data.
- [product-analytics-instrumentation](../product-analytics-instrumentation/SKILL.md) to instrument product events with quality.
- [exploratory-data-analysis-and-statistics](../exploratory-data-analysis-and-statistics/SKILL.md) for statistical analysis after validating the data.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
