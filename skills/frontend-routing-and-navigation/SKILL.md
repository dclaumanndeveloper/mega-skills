---
name: frontend-routing-and-navigation
description: "Use when implementing web routes, deep links, history, and focus restoration. Use para implementar rotas web, links diretos, histórico e restauração de foco."
---

# Web routing and navigation

## Part 1 — Review and planning

Inventory public and protected routes, legacy URLs, parameters, and direct-entry behavior. Define history, scroll and focus expectations for new navigation versus back and forward. In read-only mode, deliver a route and redirect matrix.

## Part 2 — Implementation and validation

1. Reuse the router's links and redirects. Validate parameters, return paths and permissions on the server where applicable. Keep login return targets internal and prevent redirect loops. Preserve shareable URL state and use appropriate not-found and unavailable states.
2. Update the page title and manage focus after meaningful route changes. Restore scroll and focus on history traversal where practical, without overriding anchor behavior. Handle interrupted navigation and pending edits through supported router hooks.
3. Test direct entry, refresh, history traversal, expired sessions, invalid destinations, and missing records. Deliver the route contract, changes, and browser test evidence.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Open an invoice deep link signed out, sign in, and verify the app returns to the authorized invoice and back navigation behaves as expected.

## Related skill

- [web-end-to-end-testing](../web-end-to-end-testing/SKILL.md)

In a partial installation, run equivalent checks and record pending work.
