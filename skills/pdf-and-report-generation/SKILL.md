---
name: pdf-and-report-generation
description: "Use when generating PDFs or printable reports from application data: templates, layout, fonts, pagination, accessibility (tagged PDF), performance, security, and testing of the output. Use para gerar PDFs ou relatórios imprimíveis a partir de dados da aplicação: modelos, layout, fontes, paginação, acessibilidade (PDF com tags), desempenho, segurança e testes da saída."
---

# PDF and report generation

This skill covers **generating documents from application data**. Apply the same template/data separation to formatted DOCX and XLSX with a stack-appropriate library. Escape dynamic content, keep untrusted values inert in spreadsheets, including cells beginning with `=`, `+`, `-`, or `@`, use accessible styles and headings, and verify files in target apps. See `../document-extraction-and-validation/SKILL.md` for PDF extraction, `../bulk-data-import-and-export/SKILL.md` for CSV and XLSX exports, `../learning-credential-issuance/SKILL.md` for certificates, `../transactional-notifications-and-delivery/SKILL.md` for email, and `../scheduled-jobs-and-background-processing/SKILL.md` for asynchronous jobs.

To audit and repair the accessibility structure of an existing PDF, use [pdf-accessibility-audit-and-remediation](../pdf-accessibility-audit-and-remediation/SKILL.md).

## Part 1 — Reading and diagnosis

1. Define purpose, audience, volume, format, language, page size, and accessibility or signing requirements. Consider PDF/A for archiving.
2. Compare HTML-to-PDF via a headless browser, layout libraries, reporting engines, and external services. Assess print fidelity, fonts, page breaks, template maintenance, and resource costs.
3. Review long tables, breaks, headers and footers, numbering, images, charts, special characters and scripts, localized formats, and missing data.
4. Review template injection, renderer network access, authenticated and expiring downloads, personal data in files and metadata, and retention.
5. Review off-request generation, queue limits, time and memory limits, safe retries, and storage.

In **read-only mode**, deliver findings using `Severity | Source | Evidence | Applicability/Status | Recommended action` without generating real documents.

## Part 2 — Implementation and validation

1. Separate data, template, and rendering. Embed fonts, define print CSS or library layout, and handle pagination for tables and blocks.
2. Escape dynamic content and disable or restrict renderer networking according to `../injection-and-ssrf-prevention/SKILL.md`. Isolate rendering with time and memory limits.
3. Run large reports in the background with status tracking and safe retries. Store them with authorized access and expiry.
4. For accessibility, produce tagged PDFs with reading order, alt text, and document language. Use an accessible PDF checker for public documents.
5. Compare visual output with a baseline and test high volumes, long strings, special characters, missing data, languages, and concurrency. Measure runtime and memory.

## Deliverables

Deliver templates, generator, tests including edge cases, performance measurements, security and accessibility controls, and unverified viewer or printer combinations.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a monthly report with long tables, render with a headless browser isolated from the network, repeat table headers, generate asynchronously, and use an authenticated expiring link. Test 5,000 rows and names containing accents.

In a partial installation, apply the equivalent minimum checks and record any pending work.
