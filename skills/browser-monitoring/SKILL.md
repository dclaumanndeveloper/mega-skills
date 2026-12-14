---
name: browser-monitoring
description: Use when setting up synthetic browser checks for authorized websites, diagnosing local browser resource usage, or implementing browser monitoring reports and alerts. Use também para monitoramento sintético de sites, diagnóstico de consumo no navegador local e alertas de jornada.
---

# Browser monitoring

Check websites through a browser or diagnose local tabs, extensions, and processes. Deliver an on-demand report, continuous monitoring, or both as requested.

**Execution mode.** In reviews and audits, work in read-only mode and deliver a diagnosis and prioritized plan. Modify files, CI, deployments, or environments only when authorized.

## 1. Monitor websites

- Confirm URLs, environments, authorized journeys, browsers, and success conditions. Reuse Playwright, Selenium, or the existing synthetic runner. Use isolated contexts and test data. Run steps with external effects in a test environment or with express authorization and controlled effects. Use test IDs and cleanup or idempotency for writes.
- Combine HTTP availability checks with UI checks. Verify a functional element or state after each critical step. Record JavaScript errors, relevant failed requests, and navigation and interaction timings. Use observable readiness conditions and per-step timeouts.
- Record sanitized URL, step, time, browser, duration, error, and evidence. Capture screenshots or traces when useful and permitted. Remove or restrict personal data, cookies, tokens, sensitive parameters, authenticated content, and payment details. Manage test credentials through secret storage.

## 2. Diagnose a local browser

- Identify browser, version, OS, affected profile, and symptoms. Measure CPU, memory, GPU, and networking where available using browser and OS process monitors. Repeat the same workload within a defined window and observe trends, spikes, and effects after idle periods.
- Correlate tabs, extensions, and processes with symptoms. Compare the normal profile with a clean test profile when authorized. Account for shared processes, caching, and system memory pressure before attributing a leak to one tab. Preserve tabs, sessions, and settings. Confirm authorization before closing tabs or changing extensions.
- For continuous local monitoring, prefer process aggregates. Collect tab or extension detail only within the authorized scope and document tool access limits.

## 3. Configure continuous execution

- Use an authorized persistent runner such as an existing synthetic service, scheduled CI, or system job. Set frequency, timeout, concurrency, and retention. For local monitoring, record whether the browser and machine must stay active.
- Set alert thresholds, windows, destinations, and expected actions. Group repeated failures, report recovery, and treat absent runs as monitor unavailability. Distinguish HTTP outages and journey regressions from runner, network, and credential failures.
- Test a healthy run, a controlled failure, and recovery. Verify delivery to an authorized alert channel. If no persistent runner is available, deliver the on-demand check and prepared configuration and report continuous execution as pending.

## 4. Deliver

Report what was checked, when, results, impact, and limits using `Severity | Source | Evidence | Applicability/Status | Recommended action`. For continuous monitoring, report frequency, last confirmed result, configuration state, and alert status.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If checkout returns HTTP 200 without showing the order summary, record the functional failure and inspect relevant errors. Use a test account and stop before charging unless the purchase is authorized. If local memory grows during repeated runs, compare the same load in a clean profile and identify the processes involved before assigning a cause.

See [real-user-monitoring](../real-user-monitoring/SKILL.md).

In a partial installation, use equivalent checks and record pending items.
