---
name: analytics-data-access-governance
description: "Use when analytical datasets need consistent row, column, or aggregate access across SQL, dashboards, exports, and scheduled reports. Use ao governar o acesso a dados analíticos."
---

# Access control for analytical data

## Part 1 — Reading and diagnosis

1. Inventory datasets, owners, classifications and consumption paths. Include direct SQL, views, dashboards, APIs, caches, extracts and scheduled deliveries. Identify the identity used to query and the recipient's identity when they differ.
2. Define the access matrix with profiles, regions or organizations, sensitive columns, aggregated slices and authorized operations. Record how to grant, review and revoke access. When the audience may see only aggregates, assess exposure through small groups, filters, drill-down and combinations of queries.
3. Determine where the policy is applied and how it will be kept across derivatives. Map shared credentials, copies and exported artifacts. Define which accesses to artifacts can still be revoked after generation and how to handle copies already delivered. In read-only mode, deliver the map, the findings and the test matrix.

## Part 2 — Implementation and validation

1. Reuse the authorization policies and features of the database or the analytics platform. Apply row filters, column restriction or masking and aggregation controls at the trusted query boundary. Restrict direct access to base tables, materializations and export objects. When the tool uses a service account, preserve or verify the scope of the effective consumer.
2. Tie caches and artifacts to the authorized scope and invalidate or revalidate results when permissions change. For exports and scheduled reports, verify access at execution and at delivery, including when the task is already queued. Protect stored links and files according to the policy. After revocation, verify that new queries, resends and managed downloads are blocked.
3. Test with synthetic identities. Compare queries, dashboards, drill-down, exports and schedules under different profiles. Include a revocation after queuing an export, a cache generated before the change and a service account with broader access than the recipient. Check that masking holds in derivatives and that aggregations don't reveal protected fields or groups.
4. Record grants, changes, queries and exports according to the policy, minimizing sensitive data in the logs. Use `authorization-and-tenant-isolation` for the central identity policy and `analytics-semantic-layer` for reusable metric definitions.

Deliver the access matrix, the enforcement points, the revocation procedure and the test evidence per consumption path.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If a dashboard shows all analysts data that the SQL query restricts, apply the same row and column rule in both layers and test with different profiles that exports respect the same limit.

## Related skills

- [differential-privacy-for-analytics](../differential-privacy-for-analytics/SKILL.md) to protect aggregated results with differential privacy.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
