---
name: graphql-api-design-and-security
description: "Use when designing, reviewing, or hardening GraphQL APIs, including schema design, resolver performance, query cost limits, field-level authorization, and persisted queries. Use para projetar, revisar e proteger APIs GraphQL: esquema, desempenho de resolvers, limites de custo, autorização por campo e persisted queries."
---

# GraphQL API design and security

This skill covers the particulars of GraphQL. Contract compatibility lives in `../api-contract-compatibility/SKILL.md`, documentation and SDKs in `../api-documentation-and-sdks/SKILL.md` and traffic limits in `../rate-limiting-and-backpressure/SKILL.md`.

## Part 1 — Reading and diagnosis

1. Identify the GraphQL server and libraries, the federation or gateway, the clients (web, mobile, third parties) and whether the schema is public or internal. Survey the schema, the most frequent real queries and the mutations with financial, security or administrative effect.
2. Assess the schema design: domain names and types, nullability, cursor pagination, typed errors, fields that expose internal details and a deprecation policy instead of removal. Verify that mutations take specific inputs and return the resulting state.
3. Assess resolver performance: N+1 queries, absence of per-request batching of reads, repeated calls to services and expensive fields available without limit. Compare latency and the number of database queries per operation.
4. Assess the abuse surface: query depth and complexity, aliases and operation batches that bypass limits, introspection in production, detailed error messages, field suggestions and subscriptions without connection control.
5. Assess authorization: whether the check happens per field and per object in the resolver or the domain layer, and not just at the route. Verify access to other tenants' objects through identifiers and nested fields.

In **read-only mode**, deliver the matrix `operation or field | risk | existing control | gap` and record the findings as `Severity | Origin | Evidence | Applicability/State | Recommended action`.

## Part 2 — Implementation and validation

1. Batch reads per request with one loader per entity and preserve the order and authorization scope of each call. Limit pagination and require limit arguments on list fields.
2. Enforce limits on depth, estimated complexity per field and number of operations per request, with the cost measured and not merely counted. For first-party clients, use persisted queries or an allowlist of operations. For a public API, combine query cost with the per-identity quota.
3. Apply authorization in the resolver or the domain layer, per object and per field, using the identity and tenant from the context, and not data from the query. Disable introspection and field suggestions when the schema is not public and normalize errors without internal details.
4. For subscriptions, authenticate the connection, authorize each subscription, limit the number per client and validate revocation while the connection is open.
5. Validate with synthetic data and test accounts from distinct tenants. Cover deep queries, repeated aliases, large batches, access to another tenant's object through a nested field, a mutation with invalid input and N+1 measured before and after. Confirm that legitimate operations stay within the latency budget and turn each case into a regression test.

## Delivery

Deliver the revised schema, the limits policy, the authorization rules, the performance measurements and the tests. Record operations, clients and subscriptions not yet verified, and the deprecation strategy for existing clients.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

In an orders query with items and products, measure the database queries, apply a loader per entity and confirm that the same query, made by a user from another tenant, returns an authorization error on the nested fields. Test a query nested beyond the limit and confirm it is refused.

## Related skills

- [rest-api-design](../rest-api-design/SKILL.md) for HTTP/REST APIs.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
