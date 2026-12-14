---
name: api-documentation-and-sdks
description: "Use when documenting HTTP APIs, validating OpenAPI examples, or generating and maintaining client SDKs. Use ao documentar APIs HTTP e gerar, testar ou manter SDKs de integração."
---

# API documentation and SDK generation

## Part 1 — Reading and planning

1. Read the routes, the schemas, the tests and the existing documentation. Identify the source of truth of the OpenAPI specification and the operations meant for the documentation's audience.
2. Map authentication, scopes, parameters, responses, errors, pagination, limits and idempotency according to observed behavior. Prioritize integration journeys and define which examples must run in a test environment.
3. Identify the existing SDKs, supported languages and runtimes, the generation strategy, the version policy and the distribution channels. Define which changes require client migration.
4. Deliver the inventory of divergences, the prioritized plan and the acceptance criteria for documentation, examples and SDKs. Stop here for audit requests.

## Part 2 — Implementation and testing

1. Update the specification at the source of truth. Preserve stable operation identifiers and document types, error responses and examples consistent with the API. Validate the specification and verify compatibility with versions in use.
2. Create a browsable reference and an integration guide with runnable examples. Use fictitious data and credentials provided by the test environment. Show how to configure authentication, read errors and page through results where applicable.
3. Generate SDKs from an identified version of the contract with versioned tools and configurations. Preserve extension points for hand-written code and protect public APIs from unintended changes to names and types.
4. Configure CI to validate the contract and the examples, detect stale generated artifacts and build or package each supported SDK. Run integration tests against a controlled environment. Cover success, authentication, errors, pagination and timeout and retry behavior when implemented.
5. Document compatible API and SDK versions, breaking changes and migration steps. Verify installing the generated package in a clean project and publish only when publication is authorized.
6. Deliver the specification, the reference, the examples and the SDKs within scope, with validation evidence and instructions to regenerate the clients.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

When documenting the orders API, generate the reference from the OpenAPI contract, run every example against the test environment in CI, publish a TypeScript SDK generated from the same contract and accompany a breaking change with a migration note and a new major version.

## Related skill

- [api-contract-compatibility](../api-contract-compatibility/SKILL.md) to identify breaking changes before release.
- [rest-api-design](../rest-api-design/SKILL.md) for the design of the contract to be documented.
- [api-product-and-developer-portal](../api-product-and-developer-portal/SKILL.md) for the portal and the developer journey.

## Related skills

- [cli-design-and-development](../cli-design-and-development/SKILL.md) to design and publish CLIs.
- [documentation-site-and-docs-as-code](../documentation-site-and-docs-as-code/SKILL.md) for the documentation site, navigation, versions and publishing.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
