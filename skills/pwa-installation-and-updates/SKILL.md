---
name: pwa-installation-and-updates
description: "Use when implementing installable web apps and validating manifest settings or service worker update lifecycles. Use para implementar aplicativos web instaláveis e validar manifesto ou atualizações do service worker."
---

# PWA installation and updates

## Part 1 — Review and planning

Inventory target browsers, install paths, service worker scope, release artifacts, and workloads with unsaved changes. Define supported install behavior and how updates should activate with multiple tabs. In read-only mode, deliver the compatibility and release plan.

## Part 2 — Implementation and validation

1. Configure HTTPS and a web manifest with stable identity, scope, start URL, display mode and appropriate icons. Provide installation instructions for platforms without a programmatic prompt and preserve normal browser use.
2. Version cached assets and keep worker and app versions compatible during rollout. Detect a waiting update and activate it at a safe point, coordinating open tabs and preserving unsaved state. Avoid caching personalized responses unless the project explicitly isolates and governs them. Document recovery from a broken cached release.
3. Test first launch, launch from the installed icon, multiple tabs, unsaved work, updating from an older release, and recovery on supported browsers. Deliver manifest and worker changes, upgrade and recovery procedures, and evidence.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Install a dashboard, open it in two windows, and verify that a new release activates without losing a draft.

## Related skill

- [offline-first-and-data-sync](../offline-first-and-data-sync/SKILL.md)

In a partial installation, run equivalent checks and record pending work.
