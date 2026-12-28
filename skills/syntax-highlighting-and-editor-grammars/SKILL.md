---
name: syntax-highlighting-and-editor-grammars
description: "Use when building TextMate grammars, Tree-sitter parsers and editor queries for syntax highlighting, folding and indentation. Use para criar gramáticas de editor, realce de sintaxe, indentação e dobramento de código com TextMate e Tree-sitter."
---

# Syntax highlighting and editor grammars

## Part 1 — Analysis and planning

1. Identify the language version, extensions, existing grammar licenses, editor versions and representative files, including incomplete edits.
2. Map keywords, operators, identifiers, strings, escapes and comments to standard TextMate scopes and Tree-sitter captures. Reserve resolved types and references for semantic tokens from the language server.
3. List embedded languages and delimiter rules. Define expected folds and indentation for nested blocks, blank lines and closing delimiters.
4. Set latency and memory budgets for long lines and incremental edits. Choose light, dark and high-contrast themes for visual checks.

In **read-only mode**, write only reports. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and tests

1. Define scopeName and ordered TextMate patterns. Handle escapes before terminators, bound recovery for incomplete input and avoid ambiguous nested repetition.
2. Implement Tree-sitter rules, document conflicts and add corpus trees. Target named nodes with highlights.scm, folds.scm and indents.scm. Verify captures against the installed editor plugins.
3. For embedded regions, map TextMate contentName to embeddedLanguages and include the guest grammar. In injections.scm capture @injection.content and set injection.language. Test delimiters inside strings and missing guest parsers.
4. Register contributes.languages, contributes.grammars and language configuration in VS Code and Cursor. In Neovim register the filetype and compatible parser, install queries under queries/<language>/ and enable highlighting, folding and indentation.
5. Compare scopes with semantic tokens on and off. Test Unicode, malformed input, incremental edits versus clean parses and theme contrast. Measure p95 latency and peak memory and run regression tests in CI.

## Executable reference

In `scripts/` with Node 24 run `npm ci --ignore-scripts --no-audit --no-fund` and `npm test`. With Tree-sitter CLI 0.25.10, a C compiler and POSIX shell run `sh test-tree.sh`.
Sprig supports blocks, let bindings, integers, quoted strings and # comments. The tests check TextMate scopes, time 10,000 lines, compare a syntax tree and exercise queries. Embedded languages and editor integrations are project-specific.

## Delivery

Deliver grammars, queries, integration settings, fixtures, measurements and a tested editor matrix. For a full review or audit generate technical reports in `.md` and `.pdf` following project-review-router. In a partial installation, render Markdown to PDF with summary, evidence, severity, actions and limits.

### Example

Highlight `let label = "a # b"; # note` in both engines. Only the final # starts a comment. Check that the next line returns to normal scopes.

## Related skills

- [language-server-development](../language-server-development/SKILL.md)
- [compiler-and-transpiler-development](../compiler-and-transpiler-development/SKILL.md)
- [code-formatter-development](../code-formatter-development/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
