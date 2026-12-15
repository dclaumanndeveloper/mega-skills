---
name: social-content-performance
description: "Use when analyzing published content performance on demand or producing recurring reports for YouTube, Instagram, Facebook, TikTok, and Kwai (e.g. video retention, reach and engagement reports, which posts or Shorts performed best). Use também para analisar desempenho de conteúdo publicado e gerar relatórios de retenção, alcance e engajamento (p. ex.: retenção de vídeos, relatório de alcance e engajamento, quais posts ou Shorts foram melhores)."
---

# Content performance analysis

Analyze existing publications and turn the results into testable hypotheses for the next content. Use authorized official integrations or exports provided by the user.

## 1. Define scope and sources

- Confirm platforms, accounts, publications, period, time zone and goal, such as reach, retention, engagement or conversion. Use the identifiers and links of the publications when they come from [social-content-publishing](../social-content-publishing/SKILL.md).
- For YouTube, Instagram, Facebook, TikTok and Kwai, consult the integration available for the account and check what the metrics mean. When access is missing, accept an export from the official dashboard. Identify source, extraction date, coverage, update lag and gaps. Record missing data as unavailable.
- Separate organic content from paid campaigns, distinct formats and publications of different ages. To compare recent posts, use windows of equal age, such as the first 48 hours when available.

## 2. Measure and interpret

- Present reach, impressions, views, watch time, retention, completions, clicks and interactions according to each network's support. State the unit and the denominator of computed rates. Preserve the platforms' own definitions and compare metrics across networks only when they are compatible.
- Whenever a retention curve exists, identify drop-off timestamps and relate them to script, opening, scene change or call to action. Compare with similar publications from the same account. Consider duration, exposure, traffic source and sample before attributing cause.
- Separate verified observations from hypotheses. Suggest small tests, such as changing the opening or the duration. Record the variable, the expected result, the metric and the evaluation window.

## 3. Run on demand or schedule

| Mode | Execution |
| --- | --- |
| On demand | Collect the data for the slice, make the comparison and deliver the report with the coverage available. |
| Recurring | Use an authorized scheduler with persistent access to the sources. Define frequency, time zone, slice, destination and failure behavior. Validate an initial run. |

- For recurring reports, use stable keys per account and period to avoid duplicate deliveries. Record partial failures per source and respect API limits. If there is no scheduler or persistent access, deliver the analysis available and indicate the pending step.
- Send the report to third parties only if the user authorizes the channel and the recipients. Protect the account's private data and the exported material.

## 4. Deliver

Include the period, sources, coverage, metrics with definitions, comparison, findings and prioritized tests. In recurring reports, state the next run when confirmed and the state of each integration. In partial installations, if a referenced sibling skill is not installed locally, apply the equivalent minimal check and record what was left out of scope or pending instead of failing.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Analyze published content performance by comparing audience retention for YouTube Shorts from the same account in the first 48 hours. If videos with a demonstration in the first three seconds keep more viewers in that window, propose testing the opening in the next script. Record the sample size and check the same metric after publishing.

## Related skills

- [email-marketing-campaigns](../email-marketing-campaigns/SKILL.md) to measure email campaigns.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
