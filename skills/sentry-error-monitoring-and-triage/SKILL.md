---
name: sentry-error-monitoring-and-triage
description: "Use when instrumenting or triaging Sentry errors for web, API, or mobile applications. Use ao configurar captura de erros, validar releases ou triar ocorrências no Sentry."
---

# Sentry instrumentation and error triage

## Part 1 — Reading and assessment

1. Identify apps, SDKs, Sentry projects, environments, and deployed versions. Review capture points, grouping, sampling, data filters, and event-to-release associations.
2. Scope triage to the relevant project and time range. Compare versions, event counts, affected users, and first occurrences. Review stack traces and evidence and distinguish confirmed causes from hypotheses.
3. Identify where source maps and debug symbols are built and uploaded. Identify fields that could contain personal data, credentials, or sensitive content, and check existing alerts.
4. Deliver findings, priorities, and acceptance criteria. For read-only audits or triage, stop after the report and include evidence links free of sensitive data.

## Part 2 — Implementation and testing

1. Reuse the existing integration where suitable. Configure minimum useful context, environment, and version. Preserve application error handling and prevent duplicate exception reports.
2. For web, associate source maps with distributed JavaScript using the supported SDK and build mechanism. For APIs, standardize boundary capture and verify log correlation without sending sensitive payloads.
3. For Android and iOS, upload relevant debug artifacts, such as Android mapping files and dSYMs, for the matching build. Verify JavaScript stack resolution where the app bundles JavaScript.
4. Limit upload credentials to CI and filter data before sending. Set alerts based on impact, environment, and volume, using authorized channels and permissions.
5. Generate a synthetic error per available platform in authorized staging. Check environment, release, grouping, resolved stack, and that sensitive data is absent. Record changes, evidence, and platforms awaiting validation.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a web app, configure release-aware error capture and source maps, remove personal data from events, and triage issues by frequency and user impact.

## Reference and related skills

- [OpenAI Skills — Sentry](https://github.com/openai/skills/tree/main/skills/.curated/sentry) for querying and triage. This skill adds instrumentation and validation for web and mobile builds.
- [incident-monitoring-setup](../incident-monitoring-setup/SKILL.md) for routing alerts into incident workflows.

In a partial installation, apply the equivalent minimum checks and record any pending work.

See [mobile-app-observability](../mobile-app-observability/SKILL.md).
