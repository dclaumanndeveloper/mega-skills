---
name: business-rules-engine-development
description: "Use when building a reusable business rules engine with a JSON interpreter, visual rule editor, simulation and hot-swappable revisions. Use para implementar motor de regras de negócio configurável com JSON, editor visual, simulação e ativação sem recompilar."
---

# Business rules engine development

Use to build rule evaluation and administration in the target project. For a single decision specification and table, use business-decision-table-design.

## Part 1 — Analysis and planning

1. Detect language, storage, authentication, admin UI and tests. Inventory scattered conditions, owners, consumers and external effects. Capture baseline cases and expected outcomes before replacing code.
2. Translate the approved table into a contract for facts, types, units, operators, default outcome and precedence. Map dependencies, reject cycles and identify redundant, contradictory or unreachable conditions. Document intentional overlaps and unresolved cases.
3. Plan storage by tenant, decision and immutable revision. Separate drafts, approval and active pointer. Define permissions, effective dates, audit retention, latency budget and failure behavior.

In **read-only mode**, write only reports. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and testing

1. Implement a versioned JSON schema in the detected stack with allowed fields and operators. Reject duplicate keys during parsing, ambiguous types, unknown references and excess size, depth or operation counts. Never use eval, arbitrary scripts or user-supplied queries.
2. Compile the complete revision before activation. Evaluate validated facts without side effects at a fixed time and revision. Return outcome, version, IDs and reason. Distinguish invalid inputs, no match and valid decisions. Keep authorization and effects in the calling service.
3. Build an API and accessible visual editor with decision rows, typed selectors, priorities, field validation and version comparisons. Revalidate server-side, isolate tenants and use concurrency control to prevent lost edits.
4. Simulate draft and active revisions against identical authorized cases. Display differences and matched rules without payments, production decision writes or events. Require approval of intentional differences before promotion.
5. Switch the active pointer atomically. Pin in-flight operations to their revision. Bound the compiled cache and key by tenant, decision and version. Refresh replicas and test propagation failures and rollback without rewriting history.
6. Log actor, change, time, version and rationale with minimal data. Test boundaries, ties, missing facts, isolation, concurrent edits, legacy parity and rollback. Measure p95 latency, memory and cache hits before and after.

## Executable reference

When available, run `python3 -B scripts/test_engine.py` from the skill directory. The evaluator in `scripts/engine.py` accepts decoded JSON and a trusted schema. It requires all referenced facts, combines conditions with all and selects the highest unique priority. Adapt this core to the project contract. Implement and test editor, persistence and caching in the target project.

## Delivery

Deliver code, editor, schema, migrations, tests, metrics and activation and recovery instructions. For a full review or audit, generate a technical report in both `.md` and `.pdf` following project-review-router. In a partial installation, apply the same criteria and render Markdown to PDF with summary, evidence, severity, actions and limits. Report failures and pending checks.

### Example

Simulate raising the bonus threshold from 100 to 200. For a member with a total of 150, verify the volume discount remains and the active version is unchanged.

## Related skills

- [business-decision-table-design](../business-decision-table-design/SKILL.md)
- [distributed-service-configuration](../distributed-service-configuration/SKILL.md)
- [domain-state-machine-design](../domain-state-machine-design/SKILL.md)
- [business-flow-abuse-prevention](../business-flow-abuse-prevention/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
