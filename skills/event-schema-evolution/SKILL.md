---
name: event-schema-evolution
description: "Use when reviewing, planning, implementing, or testing a change to a published event or CDC schema across producer and consumer versions. Use também para revisar, planejar, implementar e testar mudanças em esquemas de eventos publicados ou CDC entre versões de produtores e consumidores."
---

# Evolution of event and data schemas

Use the reading step to review contracts and deliver a plan. Use implementation when the request includes changes to the project. Reuse [api-contract-compatibility](../api-contract-compatibility/SKILL.md) for contract comparison.

## Part 1 — Reading, review and planning

- Work in read mode. Identify the schemas actually published, format, version, registry policy, producers, consumers, topics or queues and the retention window. Include CDC, in-flight messages, DLQ, reprocessing and known external consumers. Record the source of each piece of evidence and the dependencies still unknown.
- Compare the candidate with the versions that will coexist or can still be reprocessed. In the backward direction, verify that the new consumer reads old events. In the forward direction, verify that old consumers read new events. When the policy is transitive, check all required versions. Use the format's comparator and validate semantics, defaults, precision, enums and keys with examples.
- Classify the changes. For incompatible ones, propose field coexistence, compatible readers, consumer adaptation or a new event version. Define update order, adoption metrics, retirement criteria and rollback. Deliver a producer × consumer matrix, evidence, open items and plan.

In **read-only mode**, deliver event contracts and compatibility risks in the format `Severity | Origin | Evidence | Applicability/State | Recommended action`, without changing the project.

## Part 2 — Implementation and testing

- Implement the transition in code and in versioned schemas. Preserve the published contracts. Update schemas, serializers, readers and fixtures. If fields coexist, define the source of truth, precedence and handling of divergences. If envelopes coexist, preserve the logical identity to avoid duplicate effects.
- Configure the compatibility check in CI against the published baseline and tests with the applicable producer and consumer combinations. Cover old events from history, missing fields, boundary values and rollback during coexistence. Test one compatible change and one that must fail. A missing mandatory baseline must flag a pending check and block release per policy.
- For CDC, confirm the connector's behavior in the face of DDL and the sequence with [change-data-capture](../change-data-capture/SKILL.md). In an authorized environment, verify publishing, reading, replay and adoption metrics. Preserve the readers needed for the retention period or document the mechanism that converts the history before removing the old version.
- Deliver the changes, the verified compatibility matrix, the tests, the rollout order and the rollback procedure. State which steps were run and which still depend on access or authorization.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To replace a numeric identifier with text, preserve the existing field during the transition and introduce a text field compatible with the format. Test new consumers with old events and old consumers with new events before release. Remove the old path only after confirming adoption and the handling of retained events.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
