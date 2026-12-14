---
name: injection-and-ssrf-prevention
description: "Use when auditing or hardening input handling against SQL, NoSQL, OS command, template and header injection, XSS, path traversal, unsafe deserialization, and server-side request forgery. Use para auditar e proteger o tratamento de entradas contra injeções, XSS, path traversal, desserialização insegura e SSRF."
---

# Injection and SSRF prevention

## Part 1 — Reading and diagnosis

1. Inventory the inputs that cross a trust boundary: parameters, bodies, headers, cookies, files, queue messages, incoming webhooks and data read from other systems. For each, trace the path to sensitive sinks: database queries, system commands, template engines, file paths, deserializers, rendered HTML and the server's HTTP clients.
2. Classify each sink by the right protection technique. Queries and commands call for parameterization or closed argument lists. HTML calls for encoding according to the output context. Paths call for resolution and confinement to a base directory. Deserialization calls for data formats without arbitrary types. Calls to user-supplied URLs call for validating the resolved destination.
3. Find client-side-only validation, blocklist filters, string concatenation in queries or commands, `eval` and equivalents, native deserializers over external data and HTTP clients that follow redirects. For SSRF, check whether the destination is verified after DNS resolution and at each redirect, and whether the server can reach cloud metadata, loopback, private networks and internal services.

In **read-only mode**, deliver the matrix `input | sensitive sink | existing control | gap` and record the findings as `Severity | Origin | Evidence | Applicability/State | Recommended action`. Mark as `Pending verification` whatever depends on running in an authorized environment.

## Part 2 — Implementation and validation

1. Apply the control at the point of use, on the server and on every path that reaches the sink, including workers and admin routes. Use parameterized queries, ORMs without concatenated fragments, process execution without a shell and with separate arguments, and the output encoding of the framework's library. Treat format validation as a complementary defense.
2. For files, resolve the final path, confine it to the base directory and refuse symbolic links and names received as paths. For deserialization, replace formats that instantiate arbitrary types with validated data schemas. For templates, avoid building the template from external input.
3. For SSRF, prefer an allowlist of destinations. When the destination is free-form, resolve the name, validate the final IP against private, loopback, link-local and metadata ranges, connect to the validated IP and revalidate every redirect. Limit protocols, ports, response size and time, and require network egress to enforce the same rule.
4. Validate with harmless payloads and synthetic data in an isolated environment. Cover encoding variations, chained redirects, names that resolve to internal addresses, relative paths and legitimate content with special characters. Confirm that refused inputs trigger no query, command, file read or external request, and that legitimate flows keep working.
5. Turn each confirmed case into a regression test and record blocked attempts without storing the full payload or personal data. Act on real or third-party systems only with the authorization of the scope owner.

## Delivery

Deliver the matrix of inputs and sinks, the controls applied, the regression tests and the evidence of blocking and of the legitimate flow. Mark sinks, routes and integrations not yet verified.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

In an endpoint that downloads an image from a supplied URL, resolve the name, refuse private and metadata IPs, connect to the validated IP and revalidate every redirect. Test with a name that resolves to loopback and with a redirect to an internal address, and confirm that the legitimate image is still downloaded.

See `../cybersecurity-review/SKILL.md` for the general review and `../cybersecurity-remediation/SKILL.md` to fix confirmed findings. Use `../browser-security-headers/SKILL.md` for CSP and `../outbound-webhook-architecture/SKILL.md` for outbound webhook destinations. In a partial installation, apply the equivalent minimum checks and record what is pending.
