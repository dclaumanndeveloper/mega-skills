---
name: api-contract-compatibility
description: Use when reviewing HTTP APIs, RabbitMQ events, or gRPC contracts for breaking changes, planning compatible migrations, or configuring contract checks in CI. Use também para revisar compatibilidade de contratos de API HTTP, eventos RabbitMQ ou gRPC, checagens no CI e a descontinuação e desativação de versões antigas.
---

# API and event contracts and compatibility

Compare the candidate with the published contracts that still have consumers. Assess whether old and new versions can coexist during rollout.

**Execution mode:** for review or audit requests, stay in read-only mode (no editing files, changing CI, deploying or making environment changes) and deliver only a diagnosis and a prioritized plan. Move to implementation mode only when the request explicitly authorizes changes.

## 1. Identify contracts and versions

- Locate OpenAPI, event schemas, Protobuf files, generated clients, contract tests and CI configurations. Use the revision or artifact actually published as the baseline and record its identifier. When the baseline is unavailable, mark the check as pending.
- Identify consumers, supported versions, dependencies and update order. For events, consider in-flight messages, redeliveries and reprocessing of old messages. Verify compatibility in the directions in which distinct versions may coexist.

## 2. Compare and test

| Contract | What to verify |
| --- | --- |
| HTTP | Routes, methods, parameters, authentication, types, required fields, response codes and behavior observed by clients. Assess requests and responses separately. |
| RabbitMQ | Exchange, routing key, bindings, event type, envelope, schema and meaning of fields. Verify old producer with new consumer and the reverse combination when they are in the rollout plan. |
| gRPC | Services, methods, streaming, messages, field numbers and types. Reserve removed names and numbers where applicable and verify binary, JSON and generated-client compatibility as used. |

- Use comparators suited to the format, such as oasdiff for OpenAPI and Buf for Protobuf, according to the stack. For events, use the checker compatible with the format and the adopted schema registry. Also compare examples and behavior with contract tests when a semantic change could slip past the comparator.
- For each incompatibility, cite the contract, the changed element, the affected direction, the known consumers and the evidence. Record limitations when there are consumers or data without coverage.

## 3. Plan migration and integrate with CI

- Prefer additive changes when they are compatible with the supported clients. For incompatible changes, propose versioning or coexistence, with update order, adoption verification and a decommission criterion. Preserve the ability to reprocess messages within the defined retention.
- To deprecate a version or a field, follow an explicit cycle: announce with a shutdown date and a migration path, flag the deprecation in the response itself (for example, `Deprecation` and `Sunset` headers or fields marked deprecated in the documentation), measure usage per consumer, warn those still using it, extend the deadline only with justification and disable first in a reversible way (for example, a controlled error in a window) before the final removal. Remove only after usage reaches zero or the exception is approved.
- In CI, use an identifiable published baseline, pinned tool versions and a check with a stable name. When policy requires blocking, fail on an incompatibility without an authorized exception or when a mandatory check is unavailable. Record exceptions with owner, scope, justification and deadline.
- Test one case that passes and one that must block. Link the result to the [release review](../release-readiness-review/SKILL.md) when it is part of the process. Report whether the check ran and whether the blocking was actually verified in the project.

## Deliver

Present the baselines compared, the result per contract, the migration strategy and the CI state, reporting findings in the minimal schema `Severity | Origin | Evidence | Applicability/State | Recommended action`. Use [rabbitmq-implementation](../rabbitmq-implementation/SKILL.md) to apply topology or messaging changes. In partial installations, if a referenced sibling skill is not installed locally, apply the equivalent minimal check and record what was left out of scope or pending instead of failing.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If a producer starts requiring a new field in an event's schema, test the new consumer with an old message. If it fails, plan a step in which the consumer accepts both versions before making the field required.

## Related skills

- [rest-api-design](../rest-api-design/SKILL.md) for the design of routes, errors and pagination before versioning.
- [integration-test-dependencies](../integration-test-dependencies/SKILL.md) for consumer contract tests and test doubles.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
