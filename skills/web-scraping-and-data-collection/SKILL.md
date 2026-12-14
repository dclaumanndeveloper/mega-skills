---
name: web-scraping-and-data-collection
description: "Use when collecting data from websites or public APIs by scraping or crawling: legal and ethical limits, robots.txt, rate limits, parsing, resilience, storage, and data quality. Use para coletar dados de sites ou APIs públicas por scraping ou crawling: limites legais e éticos, robots.txt, limite de taxa, parsing, resiliência, armazenamento e qualidade dos dados."
---

# Web scraping and data collection

This skill covers **collecting data from external web sources**. See `../bulk-data-import-and-export/SKILL.md` for file imports, `../document-extraction-and-validation/SKILL.md` for document extraction, `../data-quality-validation/SKILL.md` for data quality, `../rate-limiting-and-backpressure/SKILL.md` for your service's rate limits, `../technical-seo-and-indexing/SKILL.md` for your site's SEO, and `../untrusted-code-execution-sandboxing/SKILL.md` for isolated execution. Seek legal advice when needed.

## Part 1 — Review and diagnosis

1. Define the objective and necessary data. Prefer an official source such as an API, export, feed, partnership, or open dataset.
2. Review site terms, `robots.txt`, copyright and database rights, personal data requirements (LGPD and GDPR), and content behind authentication or technical barriers. Respect authentication, CAPTCHAs, and blocks. Collect personal data only with a lawful basis. Record the decision and its approver.
3. Plan courteous collection. Identify the agent accurately, respect `robots.txt` and `Crawl-delay`, limit rates and concurrency by domain, use caching and conditional requests (`ETag`, `If-Modified-Since`), and avoid peak hours.
4. Assess resilience to JavaScript rendering, layout changes, pagination, duplicates, and intermittent failures. For a JavaScript-rendered page, prefer an openly exposed page API over a browser when its use is permitted.

In **read-only mode**, deliver the plan and findings as `Severity | Source | Evidence | Applicability/Status | Recommended action` without running collections.

## Part 2 — Implementation and validation

1. Use maintained libraries and stable selectors. Prefer structured data such as JSON-LD where available, and validate the extracted data against a schema. Treat collected content as untrusted. Keep it out of executable contexts and handle it safely before passing it to commands or queries.
2. Use backoff and jitter for retries, enforce timeouts, handle `429` and `503` with `Retry-After`, and provide a switch to pause collection.
3. Store raw data with collection date, source URL, and extractor version separately from processed data. Support reprocessing without downloading again, deduplicate, and retain provenance.
4. Test parsing with saved fixtures and rates and pagination with a test server. Run a small pilot before scaling. Track success rates, layout changes, and missing values, and alert when extraction breaks.
5. Document source, lawful basis, cadence, retention, and how to stop collection if the site owner requests it.

## Deliverables

Deliver the collection plan and assessed limits, extractor, tests, data quality and rate metrics, and remaining checks, including items requiring legal review.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Before scraping prices, look for an official API or feed. If unavailable and the terms allow collection, identify the crawler and use a low request rate. Save raw HTML, extract JSON-LD, and alert when the price field is empty.

In a partial installation, apply equivalent minimum checks and record pending items.
