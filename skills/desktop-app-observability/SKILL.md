---
name: desktop-app-observability
description: "Use when diagnosing slow launches, unresponsive windows, or native crashes in packaged Windows, macOS, and Linux desktop apps, including missing symbols and reports delayed by offline use. Use para diagnosticar abertura lenta, janelas sem resposta e falhas nativas em apps desktop empacotados para Windows, macOS e Linux."
---

# Desktop application observability

## Part 1 — Reading and assessment

1. Identify the installed builds, updater channels, operating systems, architectures, native runtime, existing collector, and incident owner. Inventory available OS crash and hang reports, artifact identities, and debug symbols.
2. Define launch milestones from process start to the first actionable window using a monotonic clock. Separate cold and warm starts and track starts with no ready marker separately from completed launch durations. Define hang detection against the UI event loop, accounting for suspend and resume.
3. Review collection settings, sensitive fields, consent requirements, offline behavior, and retention. For review-only requests, deliver `Severity | Source | Evidence | Applicability/Status | Recommended action` and record gaps without changing collection or release state.

## Part 2 — Implementation and verification

1. Reuse an approved collector. Measure startup latency, missing ready markers, hangs, and crashes separately. Group by build, OS family/version and architecture, with bounded values. Compare equivalent release cohorts and show denominators, sample coverage, and late arrival. Distinguish missing reports from zero failures.
2. Archive symbols from the exact packaged build in CI. Match each native module and architecture using PDB GUID and age on Windows, Mach-O UUID for macOS dSYMs, and ELF build ID on Linux. Keep mismatches unresolved and measure the proportion of reports resolved to actionable frames. Use [Sentry error monitoring and triage](../sentry-error-monitoring-and-triage/SKILL.md) for Sentry setup when applicable.
3. Prefer small, sanitized diagnostics. Strip secrets, personal paths, and user content before storing or transmitting reports. Restrict memory dumps to authorized diagnosis with controlled access and expiry. Bound offline queues by size and age, check collection permission again before sending, and deduplicate by event ID after retry.
4. In a test channel, validate the packaged build with a controlled crash, a recoverable UI stall, and an injected startup delay. Check the matching symbols, the alert for slow opening with steady crash rates, and offline delivery without duplicates. Record which OS and architecture combinations were exercised.
5. Define minimum sample counts and thresholds for release comparisons. Route confirmed regressions to the release owner and use [Native desktop release and distribution](../desktop-release-and-distribution/SKILL.md) for rollout and recovery. Deliver dashboards, alert criteria, test evidence, unresolved symbol coverage, and collection limits.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

A packaged Qt release opens more slowly on Windows ARM64 but its crash rate is stable. Compare cold start-to-ready percentiles with the previous release on the same OS and architecture, accounting for starts without a ready marker. Verify that a test alert fires and that a crash report captured offline resolves to the matching build after upload.

In a partial installation, apply equivalent minimum checks and record what is pending.
