---
name: threat-hunting-and-attack-coverage
description: "Use when proactively looking for attacker activity that existing alerts miss, or measuring detection coverage against MITRE ATT&CK: hypothesis-driven hunts, telemetry gaps, threat intelligence indicators, and turning findings into detections (e.g. we have no alerts but suspect a compromise, which attacker techniques can we see, hunt for persistence or lateral movement, new threat report applies to us). Use para procurar de forma proativa atividade de atacantes que os alertas existentes não pegam, ou medir a cobertura de detecção contra o MITRE ATT&CK: caças orientadas por hipótese, lacunas de telemetria, indicadores de inteligência de ameaças e transformação dos achados em detecções (p. ex.: sem alertas mas suspeita de comprometimento, quais técnicas de atacantes conseguimos ver, caçar persistência ou movimento lateral, novo relatório de ameaça se aplica a nós)."
---

# Threat hunting and ATT&CK coverage

## Part 1 — Review and planning

1. Define whether the hunt investigates a suspicion, evaluates visibility for a priority technique, or measures coverage. Record authorized environments, accounts, time ranges, data-access approvers, and personal data that may appear. Review asset inventories, log sources, and existing detections.
2. Prioritize techniques by deployed technology, high-value assets, past incidents, and relevant threat reports. Map selected MITRE ATT&CK techniques to the telemetry that would show them. Record which have detections, which have telemetry only, and which lack telemetry.
3. State each hypothesis in testable terms. Identify expected observable behavior, likely evidence sources, the query, legitimate explanations, and criteria for confirming, refuting, or leaving it inconclusive. Record intelligence indicator sources, dates, confidence, and validity. Prioritize behavioral evidence because individual indicators such as IP addresses and hashes can become stale.
4. Deliver hypotheses, the coverage map and telemetry gaps, and the hunt plan. For analysis requests, finish with the report.

## Part 2 — Execution and validation

1. Run read-only queries within the agreed scope and window. Record the exact query, data version, time range, and result per hypothesis. Establish a normal baseline and document known legitimate exceptions such as automation and service accounts.
2. Investigate suspicious results and classify them as confirmed, explained false positives, or inconclusive due to missing data. Preserve evidence with [incident-evidence-preservation](../incident-evidence-preservation/SKILL.md). For confirmed malicious activity, activate [incident-response](../incident-response/SKILL.md) before making environmental changes.
3. Convert useful, repeatable queries into tested detections with [security-detection-engineering](../security-detection-engineering/SKILL.md). Include false-positive criteria and retire queries that no longer provide value.
4. For telemetry gaps, propose collection, costs, and retention. Prioritize by risk and document the distinction between missing evidence and absence of activity in conclusions.
5. Validate coverage with authorized synthetic events or a benign tabletop exercise in a test environment. Confirm the query or rule finds the expected signal.
6. Deliver hypotheses, queries, results, false positives, new detections, before-and-after coverage, remaining gaps, and the next hunt plan.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To look for persistence on Linux servers, query 30 days of logs for scheduled jobs and SSH keys added outside approved changes. Account for known automation, turn the query into a tested detection, and record missing logs from ephemeral containers.

## Related skills

- [security-detection-engineering](../security-detection-engineering/SKILL.md) to turn findings into detections.
- [security-audit-logging](../security-audit-logging/SKILL.md) for telemetry.
- [incident-response](../incident-response/SKILL.md) for confirmed malicious activity.
- [incident-evidence-preservation](../incident-evidence-preservation/SKILL.md) for preserving evidence.
- [defensive-red-team](../defensive-red-team/SKILL.md) to evaluate detection with defensive exercises.

In a partial installation, apply equivalent minimum checks and record pending items.
