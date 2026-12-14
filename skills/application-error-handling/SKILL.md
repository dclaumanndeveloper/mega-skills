---
name: application-error-handling
description: "Use when designing or auditing how an application detects, classifies, propagates, retries, logs, and reports errors to users and callers. Use para projetar ou auditar como uma aplicação detecta, classifica, propaga, repete, registra e comunica erros a usuários e chamadores."
---

# Application error handling

This skill covers **error handling in application code**. See `../sentry-error-monitoring-and-triage/SKILL.md` for error triage, `../systematic-bug-diagnosis/SKILL.md` for investigating bugs, and `../microservices-observability/SKILL.md` for service observability.

## Part 1 — Reading and assessment

1. Inspect swallowed exceptions, broad catches, inconsistent error codes, exposure of internals, unbounded retries, and context-free logs. Map boundaries where errors cross input, domain, persistence, external service, and queue layers.
2. Classify invalid input, business-rule violations, unauthorized access, missing resources, conflicts, unavailable dependencies, and internal defects. Verify handling, response codes, and messages for each class. Distinguish expected failures from unexpected defects.
3. Review security and privacy of responses and logs. Look for exposed stack traces, personal data or secrets, and messages that reveal whether accounts or resources exist.

In **read-only mode**, deliver a matrix using `Boundary | Error | Current handling | Gap` and record findings using `Severity | Source | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Define a taxonomy and consistent response with a stable code, safe user message, and correlation ID. Translate low-level errors into domain errors at boundaries. Keep original causes available for internal diagnosis.
2. Handle errors at the layer that can make a decision. Propagate the rest, avoid empty or overly broad catches, release resources, and preserve state consistency after partial failure.
3. Separate transient and permanent failures. Bound retries to safe or idempotent operations with exponential backoff and jitter, following `../idempotency-and-reconciliation/SKILL.md`. Set external call timeouts. On persistent failure, degrade the feature or stop with a clear message.
4. Log each error once at the appropriate level and location, with useful operation, identifier, version, and correlation context and sensitive data omitted. Report unexpected defects to the error tracker and avoid alerts for expected user errors.
5. Test invalid inputs, outages, timeouts, mid-operation failures, duplicate retries, and response formats. Verify safe messages, consistent state, and correlation in logs.

## Deliverables

Deliver the taxonomy, response format, propagation and retry rules, failure tests, logging changes, and outstanding boundaries and integrations.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Translate a payment provider failure at an endpoint into a dependency-unavailable error. Return a stable code and correlation ID, retry only idempotent work with backoff, and keep the original cause in internal logs.

In a partial installation, apply the equivalent minimum checks and record any pending work.
