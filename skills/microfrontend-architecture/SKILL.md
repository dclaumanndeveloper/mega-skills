---
name: microfrontend-architecture
description: "Use when designing frontend composition with independently deployed route or feature modules. Use ao planejar ou revisar microfrontends com composição e publicação independentes."
---

# Microfrontend architecture

## Part 1 — Review and diagnosis

1. Map journeys, owners, routes, and concrete reasons for independent deployments. Compare route-level, server-side, and browser-runtime composition. Assess loading performance, availability, accessibility, and version coordination. Record how separation addresses the specific need.
2. Define each module's contract with the host. Include versions, routes and deep links, navigation, session, events, layout, focus, and failure behavior. Assign ownership of shared dependencies, state, and styles. Verify the trust boundary for loaded artifacts and enforce authorization on the server.
3. Choose a pilot route and record version combinations that must coexist. Define loading targets, rollout criteria, and rollback criteria. In read-only mode, deliver the map, proposed contracts, and test plan.

## Part 2 — Implementation and validation

1. Integrate the pilot route using the platform's composition mechanism. Preserve URLs, query parameters, authorized redirects, browser history, titles, and focus. Reuse `design-system-and-component-library` for visual identity and common interactions. Limit shared APIs to the contract and keep internal module state decoupled.
2. Produce immutable versioned artifacts and explicitly associate HTML, manifests, and files. Resolve only compatible and authorized modules. Retain files referenced by cached pages for the defined coexistence and rollback window. For browser composition, treat scripts that run in the same page as trusted code with access to application context.
3. Test deep links, reloads, and navigation across modules. Validate mixed host and route versions, sessions, authorization, accessibility, and loading under network failures. Simulate an unavailable module, an older manifest, and cached HTML pointing to older files. Verify that the rest of the application remains navigable and the affected route displays the expected fallback.
4. Rehearse publishing and rolling back the pilot route independently. Verify that routing returns to a compatible version without republishing the whole application and that open sessions remain usable or receive a defined recovery path. Compare latency, artifact size, errors by version, and impact on other journeys. Use `monorepo-build-and-ci` for build automation where applicable.

Deliver the composition map, contracts and compatibility matrix, pilot route or proposal, and evidence for rollout, failure handling, and rollback.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To split an interface across teams, define route-level composition, shared dependencies, and module contracts. Verify that one module can deploy independently.
