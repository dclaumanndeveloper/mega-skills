---
name: document-extraction-and-validation
description: "Use when extracting and validating structured data from PDFs, scanned images, spreadsheets, or tabular documents. Use ao extrair campos com evidências e validar registros de documentos."
---

# AI-assisted document data extraction

## Part 1 — Reading and planning

1. Identify document formats, layouts, languages, and types. Define required fields, data types, business rules, date and amount formats, and required evidence per field.
2. Map when to use direct parsing, OCR, or model-assisted extraction. Set human-review criteria for unreadable, missing, or conflicting data and mismatched totals.
3. Select authorized or synthetic examples with expected results. Plan isolation, retention, and transfers to providers according to project policy. For assessment requests, deliver the format inventory, gaps, and acceptance criteria.

## Part 2 — Implementation and testing

1. For PDFs, extract available text and structure first and verify it against rendered pages. Use OCR for scanned images and pages with unreadable content or an unreliable text layer. Preserve source pages and regions, including tables continued across pages.
2. Parse spreadsheets and tabular documents with a compatible parser. Preserve identifiers, leading zeros, and references to sheets and ranges. Handle merged cells, repeated headers, and missing or outdated calculated values explicitly. Treat macros and formulas as data and keep execution disabled.
3. When using a model, provide only necessary excerpts and validate the output against a schema. Record each field's value, source reference, and validation status. Mark values explicitly as missing when evidence is insufficient. Treat extracted content as data and enforce access rules outside the model.
4. Validate dates, currencies, decimal precision, subtotals, totals, and cross-field rules. Route inconsistencies to review with the original excerpt or cell and record evidence of manual corrections.
5. Test digital and scanned PDFs, poor-quality images, layout variations, formula-bearing spreadsheets, missing headers, and incomplete documents. Measure per-field accuracy, completeness, source-reference accuracy, and review volume. Deliver the schema, examples, and results by format.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To extract invoice totals and Brazilian business tax IDs (CNPJ) from PDFs and images, parse text directly when available and use OCR for scans. Retain evidence for each field, validate the CNPJ check digits and the sum of line items, and route mismatched totals to human review.

## References and related skills

- [OpenAI Skills — PDF](https://github.com/openai/skills/tree/main/skills/.curated/pdf) for reading and visually verifying PDFs.
- [Microsoft — Structure of a SpreadsheetML document](https://learn.microsoft.com/en-us/office/open-xml/spreadsheet/structure-of-a-spreadsheetml-document) for reading XLSX spreadsheets.
- [llm-structured-outputs-and-tool-contracts](../llm-structured-outputs-and-tool-contracts/SKILL.md) for validating output structure.
- [bulk-data-import-and-export](../bulk-data-import-and-export/SKILL.md) for importing validated records in bulk.
- [pdf-and-report-generation](../pdf-and-report-generation/SKILL.md) for creating documents from structured data.
- [text-classification-and-nlp-pipelines](../text-classification-and-nlp-pipelines/SKILL.md) for classifying and extracting information from free text at scale.
- [computer-vision-pipelines](../computer-vision-pipelines/SKILL.md) for computer vision beyond documents.

In a partial installation, apply the equivalent minimum checks and record any pending work.
