---
name: bulk-data-import-and-export
description: "Use when building or reviewing bulk CSV and XLSX data import and export. Use ao planejar, implementar ou revisar importação e exportação de dados em lote."
---

# Bulk data import and export

## Part 1 — Reading and planning

1. Read the project's models, business rules, permissions, queues and file flows. Define entities, columns, types, format version, limits and conventions for encoding, delimiter, dates and decimals for CSV and XLSX.
2. For import, define business keys, duplicate handling, updatable fields, the policy for invalid rows and the atomicity guarantee per batch or per row. Define the content of the preview and the error report.
3. For export, define filters, per-account scope, allowed fields, the consistency expected during concurrent changes and how long the generated file stays available.
4. Deliver the input and output contract, the acceptance criteria and the processing plan. For review requests, close with the diagnosis and the proposed actions.

## Part 2 — Implementation and testing

1. Validate the file and its format with libraries from the stack. Limit bytes, rows, cells and XLSX expansion. Read the data without running formulas or macros. Preserve identifiers with leading zeros and reject format ambiguities per the contract.
2. Generate a preview without writing business records. Bind the confirmation to the validated file and mapping and revalidate permissions and rules at processing. Report errors by row and column with messages that avoid exposing other accounts' data.
3. Process large batches in the background with bounded memory. Reuse the business rules and record progress and results. Ensure idempotency per operation and suitable uniqueness constraints. In partial processing, write each block's checkpoint together with the changes or ensure idempotent reprocessing.
4. Generate exports in the background when volume requires it. Apply filters and permissions on the server, use stable pagination and respect the defined consistency. Export text as text in spreadsheets and protect user-controlled fields from being interpreted as formulas. Keep the file private, authorize the download and apply expiry.
5. Test small and large files, invalid formats, concurrent duplicates, partial failure, resume, permission revocation and isolation between accounts. Check the totals of rows read, accepted, rejected and exported, plus the fields and filters of samples.
6. Deliver the changes, sample files, test evidence and diagnostic instructions for interrupted or rejected tasks.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To import customers by CSV, show a preview with the invalid rows and the reason, handle duplicates by business key updating only the allowed fields, process in per-row atomic batches and generate an error report the person downloads and fixes without resending the correct rows.

## Related skills

- [file-upload-and-object-storage](../file-upload-and-object-storage/SKILL.md) to receive and deliver files.
- [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md) for recovery and reprocessing without duplication.
- [document-extraction-and-validation](../document-extraction-and-validation/SKILL.md) to extract data from documents.
- [entity-resolution-and-record-linkage](../entity-resolution-and-record-linkage/SKILL.md) to link duplicate records.
- [web-scraping-and-data-collection](../web-scraping-and-data-collection/SKILL.md) to collect data from sites and public APIs.
- [pdf-and-report-generation](../pdf-and-report-generation/SKILL.md) to generate PDFs and reports from the data.
- [spreadsheet-modeling-and-automation](../spreadsheet-modeling-and-automation/SKILL.md) for models and automation inside the spreadsheet.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
