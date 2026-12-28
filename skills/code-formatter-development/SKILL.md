---
name: code-formatter-development
description: "Use when building a source code formatter or pretty printer with idempotent output, range formatting and comment preservation. Use para criar formatadores de código com regras de estilo, formatação ao salvar e preservação de comentários."
---

# Code formatter development

## Part 1 — Analysis and planning

1. Identify language version, grammar, parser, whitespace-sensitive constructs, generated files and representative sources.
2. Inspect project configuration, EditorConfig and CI. Record precedence for explicit flags, project rules and defaults. Resolve conflicting format-on-save providers.
3. Compare concrete syntax trees with AST plus original tokens. Map comments, directives, literal spelling, line endings and ignored regions to their source spans.
4. Agree on expected layouts, supported syntax, maximum nesting and latency budgets for whole documents and editor selections.

In **read-only mode**, write only reports. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and tests

1. Parse before writing. Preserve comments and significant tokens. Model indentation, groups and soft breaks deterministically. Reject unsafe rewrites and syntax errors without partial output.
2. Expand selections to safe syntax boundaries. Reuse unchanged subtrees for incremental parsing and invalidate enclosing groups when line widths change. Keep unrelated bytes unchanged.
3. Share one engine between CLI and LSP. Implement textDocument/formatting and textDocument/rangeFormatting with negotiated offsets and version checks. Enable one provider on save and test cancellation.
4. Compare expected output, parsed structure ignoring positions, comment order and runtime fixtures. Assert format(format(input)) equals format(input). Test Unicode, escapes, CRLF, invalid syntax and embedded languages.
5. Measure p95 time and peak memory on small edits and large files. Run check mode in CI and separate bulk formatting from functional changes.

## Executable reference

In `scripts/` with Python 3.10+, run `python3 -B test_formatter.py`. Pipe UTF-8 through `python3 formatter.py`. With `--check`, exit codes 0, 1 and 2 indicate clean, changes needed and error.
Use `--config style.json` containing `{"indent":4}` or override with `--indent 2` (1–8). Select inclusive one-based lines with `--lines 2 4`.
The example validates the entire document. Its line-based DSL supports named blocks, integer or JSON string assignments and # comments. It has no incremental parser or editor server.

## Delivery

Deliver the formatter, configuration, compatibility limits, test evidence and measurements. For a full review or audit, generate technical reports in `.md` and `.pdf` following project-review-router. In a partial installation, render Markdown to PDF with summary, evidence, severity, actions and limitations.

### Example

Build a formatter for a DSL that turns `x="a  # b"# note` into `x = "a  # b"  # note` and keeps that output on a second pass.

## Related skills

- [language-server-development](../language-server-development/SKILL.md)
- [custom-linter-and-static-analysis](../custom-linter-and-static-analysis/SKILL.md)
- [compiler-and-transpiler-development](../compiler-and-transpiler-development/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
- [syntax-highlighting-and-editor-grammars](../syntax-highlighting-and-editor-grammars/SKILL.md)
