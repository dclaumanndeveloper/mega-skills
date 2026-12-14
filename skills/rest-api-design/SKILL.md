---
name: rest-api-design
description: "Use when designing or reviewing the shape of HTTP/REST APIs: resources and URLs, methods and status codes, error format, pagination, filtering, idempotency, and conventions. Use para projetar ou revisar o desenho de APIs HTTP/REST: recursos e URLs, métodos e códigos de status, formato de erro, paginação, filtros, idempotência e convenções."
---

# HTTP/REST API design

This skill defines **how the API is modeled and behaves**. Compatibility between versions lives in [api-contract-compatibility](../api-contract-compatibility/SKILL.md), documentation and SDKs in [api-documentation-and-sdks](../api-documentation-and-sdks/SKILL.md), GraphQL in [graphql-api-design-and-security](../graphql-api-design-and-security/SKILL.md), usage limits in [rate-limiting-and-backpressure](../rate-limiting-and-backpressure/SKILL.md) and authorization in [authorization-and-tenant-isolation](../authorization-and-tenant-isolation/SKILL.md).

## Part 1 — Reading and planning

1. Read the existing API, the domain and the consumers. Identify the resources (domain nouns), their relationships and the use cases that need their own action, such as "cancel order". Define consistent, plural names and a shallow URL hierarchy.
2. Review the use of methods: `GET` without side effects, `POST` to create or run actions, `PUT` and `PATCH` with clear semantics, idempotent `DELETE`. Check the status codes: 201 with `Location`, 204 without a body, 400 and 422 for invalid input, distinct 401 and 403, 404, 409 for conflict and 429 for rate limiting.
3. Review the error format: a single, stable structure (for example, the JSON problem details standard), a machine-readable code, a useful message without internal details and a correlation identifier.
4. Review collections: cursor pagination for changing data, a maximum limit, documented ordering and filters with allowed fields, and search that does not expose unauthorized fields. Review types and formats: dates in an international standard, monetary values without floating point, enumerations and nulls.
5. Review non-idempotent operations: offer an idempotency key for creations and charges, and an `ETag` or version for concurrent updates.

In **read-only mode**, deliver the findings in the format `Severity | Origin | Evidence | Applicability/State | Recommended action`, without changing the project.

## Part 2 — Implementation and validation

1. Define the contract first, in OpenAPI, and generate or validate the implementation against it. Standardize errors, pagination and filters in one central place instead of repeating them per route.
2. Validate all input on the server (types, sizes, enumerations) and return errors per field. Do not return more data than the consumer needs and avoid exposing sequential identifiers when that makes enumeration easier.
3. Make changes compatible: add optional fields instead of changing meanings, and use [api-contract-compatibility](../api-contract-compatibility/SKILL.md) to check for breaks in CI. Define the versioning and deprecation policy before the first public version.
4. Apply suitable cache and security headers, compression and limits on body size and response time. Log each request with the correlation identifier, without sensitive data.
5. Test the success and error paths, pagination at the limits, invalid filters, repeated requests with the same idempotency key, concurrent update and responses to malicious input.

## Delivery

Deliver the OpenAPI contract, the conventions adopted, the changes, the contract tests and the compatibility and versioning decisions.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For an orders resource, use `POST /orders` with an idempotency key and a 201 response, `GET /orders` paginated by cursor with a maximum limit, `409` for an update with a stale version and standardized errors with a code and correlation identifier.

## Related skills

- [api-contract-compatibility](../api-contract-compatibility/SKILL.md) to detect changes that break consumers.
- [api-documentation-and-sdks](../api-documentation-and-sdks/SKILL.md) to document and generate clients from the contract.
- [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md) for safe repetition of operations.
- [api-product-and-developer-portal](../api-product-and-developer-portal/SKILL.md) to offer the API as a product.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
