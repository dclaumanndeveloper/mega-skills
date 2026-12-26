---
name: secure-mcp-server-development
description: "Use when building an MCP server or auditing and hardening an existing one. Use ao criar ou revisar servidores MCP com controles de identidade, autorização e proteção de dados."
---

# Secure MCP server development

For MCP client lifecycle and tool discovery use [mcp-client-and-tool-discovery](../mcp-client-and-tool-discovery/SKILL.md).

## Part 1 — Review and diagnosis

1. Identify clients, transports, SDK, integrations, and trust boundaries. For new servers, define necessary tools and resources. For existing servers, inventory handlers, credentials, read and write operations, and external destinations.
2. For each operation, describe inputs, outputs, accessible data, side effects, permissions, and confirmation requirements. Identify the source of user and organization identity and where to enforce authorization for each resource.
3. Review authentication, schema validation, isolation, handling of external content, logging, and execution limits. Record evidence, priorities, and acceptance criteria. For audits, finish with the report.

## Part 2 — Implementation and tests

1. Use a maintained SDK and validate inputs and outputs with explicit schemas. Keep tools focused and document effects and errors. Preserve compatible contracts in existing servers and version breaking changes.
2. For remote transport, follow the MCP authorization specification and verify identity before protected operations. Authorize by tool and resource, derive scope from authenticated identity, and use scoped credentials for outbound requests. For local transport, restrict process permissions and accessible directories to what is necessary.
3. Treat documents and provider content as data. Enforce permissions and confirmations outside text processed by the model. Validate outbound destinations and bound volume, time, and concurrency. Keep tokens, secrets, and sensitive content out of logs.
4. For external effects, use the available trusted confirmation mechanism and apply idempotency for retries. Log the identity, resource, operation, and result according to project policy.
5. Test with test clients and synthetic data. Cover tool discovery and invocation, invalid inputs, permitted and denied access, isolation between users, revocation, confirmation, and dependency failure. Include regression tests for existing supported clients.
6. Deliver the tool inventory, permission matrix, changes, test evidence, and limitations of verified clients and transports.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For an MCP server that accesses files, require authentication, restrict each tool to approved directories, validate inputs, and verify that out-of-scope requests are denied.

## Reference and related skills

- [Anthropic Skills — MCP Builder](https://github.com/anthropics/skills/tree/main/skills/mcp-builder) for planning, developing, and evaluating MCP servers. This skill adds auditing of existing servers and per-operation control validation.
- [authorization-and-tenant-isolation](../authorization-and-tenant-isolation/SKILL.md) for resource permissions and organization isolation.
- [secrets-and-credential-management](../secrets-and-credential-management/SKILL.md) for integration credentials.

In a partial installation, apply equivalent minimum checks and record pending items.
