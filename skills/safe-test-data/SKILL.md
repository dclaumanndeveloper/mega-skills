---
name: safe-test-data
description: Use when generating synthetic test data or masking authorized datasets for development, CI, load testing, migrations, or staging. Use também para gerar dados sintéticos ou mascarar cópias autorizadas para testes e homologação.
---

# Safe data for testing and staging

Prepare data that covers expected behavior and edge cases while preserving contracts, relationships, and relevant workload characteristics.

## 1. Define requirements

- Identify destination environment, engines and formats, schema version, volume, scenarios, consumers, and acceptance criteria. Reuse project generators, fixtures, seeds, and pipelines.
- Identify keys, references, constraints, relevant distributions, and business rules. Include allowed nulls, precision limits, dates, and error states. Use [data-quality-validation](../data-quality-validation/SKILL.md) to verify rules and [data-lineage-catalog](../data-lineage-catalog/SKILL.md) to find replicated fields and dependencies.

## 2. Generate synthetic data

- Build small fixtures for regression tests and configurable datasets for load tests or migrations. Pin random seeds and reference dates when reproducibility matters. Record generator version, parameters, and commands.
- Create related records in dependency order. Preserve boundary values and consistency among line items, totals, and states. Use test addresses, fictional identifiers, and payment sandboxes. Isolate email, SMS, webhooks, and other external integrations.

## 3. Mask an authorized copy

- Confirm authorization for the source, selection, processing, and destination. Extract only necessary data through read-only access. Process raw data in an isolated, restricted area before transferring to staging, CI, or other consumer environments.
- Inventory direct and indirect identifiers, free text, JSON, attachments, logs, and secrets. Drop unnecessary fields and replace sensitive values. Use consistent cross-table mappings where needed and test collisions, uniqueness, and referential integrity. Protect mapping tables and keys separately.
- Assess reidentification risk from rare combinations and joins to other sources. Treat pseudonymized data as sensitive. Keep output blocked when original identifiers, secrets, or insufficient masking coverage remain. Apply retention policy to intermediate copies and results.

## 4. Verify and deliver

- Check schema, relationships, business rules, scenario coverage, and size. Scan for residual sensitive data and review unstructured fields in the protected environment. For load tests, compare relevant distributions and document simplifications.
- Load into an authorized test destination and run relevant workflows, including reseeding or reimporting where supported. Confirm use of test credentials and destinations.
- Deliver the generator or pipeline, fixtures or access reference, reproducible instructions, and a sanitized report with tests, limitations, and pending checks. In a partial installation, use equivalent minimum checks for unavailable related skills and document scope gaps.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To test order rounding, generate fictional customers, line items, and sandbox payments with discounts and boundary values. If an authorized copy is needed, replace identities consistently across tables and validate totals and references before release.

In a partial installation, apply the equivalent minimum checks and record any pending work.
