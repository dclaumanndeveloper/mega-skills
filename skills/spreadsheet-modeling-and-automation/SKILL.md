---
name: spreadsheet-modeling-and-automation
description: "Use when designing, auditing or automating spreadsheets in Excel or Google Sheets: model structure with separate inputs, calculations and outputs, formulas and named ranges, data validation, protection, error checking, version control, and scripted automation with Apps Script or office scripts (e.g. the sheet is slow and full of errors, formula breaks when rows are added, audit a financial model, automate a recurring report). Use para projetar, auditar ou automatizar planilhas no Excel ou no Google Sheets: estrutura do modelo com entradas, cálculos e saídas separados, fórmulas e intervalos nomeados, validação de dados, proteção, verificação de erros, controle de versão e automação com Apps Script ou scripts do Office (p. ex.: planilha lenta e cheia de erros, fórmula quebra ao inserir linhas, auditar um modelo financeiro, automatizar um relatório recorrente)."
---

# Spreadsheet modeling and automation

To audit and fix accessibility barriers in existing Office files, use [office-document-accessibility-remediation](../office-document-accessibility-remediation/SKILL.md).

## Part 1 — Review and diagnosis

1. Identify the spreadsheet's purpose, users, decisions it supports, and how critical its results are, such as for financial reporting, forecasting, or operational controls. Record the platform (Excel or Google Sheets), version, data volume, sharing, and concurrent editing.
2. Map sheets, inputs, calculations, outputs, external sources, and dependencies between sheets. Look for hard-coded numbers in formulas, merged cells in data areas, fixed ranges, circular references, inconsistent formulas within a column, and data mixed with formatting and comments.
3. Check data types (text, numbers, and dates), duplicates, blanks, errors hidden with functions such as `IFERROR`, volatile functions and lookup bottlenecks, and totals that disagree with the source. Reconcile key outputs with an independent source.
4. Assess operational risks such as access control, formula editing permissions, missing history, conflicting email copies, sensitive or personal data, and dependence on a single person.
5. Deliver the diagnosis with evidence by cell or range, prioritized findings, and acceptance criteria. For audit requests, finish with the report.

## Part 2 — Implementation and validation

1. Organize the model into sheets for inputs and assumptions with units and sources, calculation sheets, and output and reporting sheets. Give each value a single home, keep constants visible outside formulas, and format inputs consistently.
2. Use structured tables and named ranges so formulas adjust as rows and columns are inserted. Standardize formulas within each column, replace repeated slow lookups with suitable functions such as `XLOOKUP` or `INDEX`/`MATCH`, limit volatile functions and array formulas, and document assumptions.
3. Validate inputs with dropdowns, type and range restrictions, clear error messages, and consistency checks such as control totals, balance reconciliation, and row counts. Surface errors in a dedicated verification area or sheet.
4. Lock formula cells, keep input cells editable, restrict editing access, and keep a single shared version with change history. Record significant changes. Use a second reviewer for critical models and keep the logic in a tested repository where feasible.
5. Use Apps Script or Office Scripts for repetitive work, data refresh and consolidation, and report generation and delivery. Add scheduled triggers, error handling, execution logs, and credentials outside source code per [secrets-and-credential-management](../secrets-and-credential-management/SKILL.md). Move large or complex processing to a database or script and use the spreadsheet for presentation.
6. Test known scenarios by hand, change each main input, and verify outputs. Insert and remove rows, test boundary, blank, and invalid values, and verify that automation is idempotent and handles partial failures. Reconcile final results with the source.
7. Deliver the restructured spreadsheet, documentation of purpose, inputs, assumptions and refresh steps, embedded checks, scripts, test evidence, and accepted residual risks.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a budget model that breaks when rows are inserted, move assumptions to an input sheet, convert data to a structured table with named ranges, replace constants in formulas with references, reconcile totals to the ledger, and protect formula cells.

## Related skills

- [bulk-data-import-and-export](../bulk-data-import-and-export/SKILL.md) for batch CSV and XLSX imports and exports.
- [data-quality-validation](../data-quality-validation/SKILL.md) for data quality checks.
- [data-visualization-and-dashboards](../data-visualization-and-dashboards/SKILL.md) for charts and dashboards.
- [pdf-and-report-generation](../pdf-and-report-generation/SKILL.md) for reports generated from spreadsheets.
- [monetary-data-and-currency-conversion](../monetary-data-and-currency-conversion/SKILL.md) for monetary values and rounding.

In a partial installation, apply equivalent minimum checks and record pending items.
