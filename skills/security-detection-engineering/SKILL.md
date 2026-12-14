---
name: security-detection-engineering
description: "Use when designing, testing, or tuning defensive security detections from audit telemetry. Use para criar, validar e ajustar regras defensivas de detecção a partir de eventos de segurança e auditoria."
---

# Security detection engineering

## Part 1 — Review and diagnosis

1. Define the condition to investigate, the covered environment, the owner, and the triage action. For example, look for an administrative privilege grant without a linked approved change.
2. Map the required sources and fields, such as actor, target, outcome, tenant, and timestamp. Verify coverage, ingestion delay, schema, and identifier quality. Distinguish missing evidence from absence of activity.
3. Identify similar legitimate operations. Define correlation with approvals and exceptions, including scope, owner, and expiration. Agree on acceptance criteria for latency, duplication, volume, and false positives.

In **read-only mode**, deliver `Hypothesis | Telemetry | Expected logic | Gaps | Tests`. Record findings as `Severity | Source | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Version the rule in the available engine with a stable ID, schema dependencies, window, grouping key, severity, owner, and triage procedure. Correlate events within the correct account or tenant. Include only necessary context and access-controlled evidence references in alerts.
2. Test with synthetic events that should fire, similar legitimate cases, and expired exceptions. Cover window boundaries, duplicates, out-of-order and late events, and missing fields. Verify that collection gaps and schema changes emit a separate health signal.
3. Verify alert counts, event correlation, and routing through a test destination. Track event, ingestion, and detection timestamps separately to measure delay. Confirm retries do not duplicate alerts for one occurrence.
4. Evaluate without operational notifications in staging or via authorized replay of sanitized events. Compare results and delay with acceptance criteria. Measure accuracy on labeled examples and record sample gaps. Tune conditions and exceptions based on review.
5. Enable notifications gradually after validating the rule and triage procedure. Monitor volume, delay, and source health, define rollback criteria, and rerun regression tests after rule or schema changes.

## Deliverables

Deliver rules, synthetic fixtures, test results, observed metrics, coverage, and rollout and rollback procedures. Record missing sources and unverified scenarios.

See `../security-audit-logging/SKILL.md` for producing evidence and `../incident-monitoring-setup/SKILL.md` for routing. Use `../threat-hunting-and-attack-coverage/SKILL.md` to investigate activity existing rules may miss.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To detect an administrative grant without a linked approved change, map actor and target fields, correlate with change requests, validate with observed and synthetic events, measure false positives for two weeks, and document triage.

In a partial installation, use equivalent collection and routing procedures.
