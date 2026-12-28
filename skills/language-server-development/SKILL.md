---
name: language-server-development
description: "Use when building a Language Server Protocol (LSP) server for editor completion, diagnostics, navigation and refactoring. Use para desenvolver servidores de linguagem LSP com autocompletar, diagnósticos, navegação e renomeação de símbolos em editores."
---

# Language server development

## Part 1 — Analysis and planning

1. Identify the language, extensions, manifests, project roots, SDK and editor versions.
2. Reuse the parser and abstract syntax tree (AST). Map declarations, scopes, imports and references even in incomplete code.
3. Define cache keys by URI and version, dependency invalidation and memory and latency budgets using a representative project.
4. Map each LSP capability to its required analysis and client support. Distinguish document-local and cross-file operations.

In **read-only mode**, preserve code and configuration and write only reports. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and testing

1. Negotiate capabilities during `initialize`, reserve stdout for JSON-RPC and handle cancellation, `shutdown` and `exit`.
2. Synchronize open, incremental change and close events. Honor negotiated position encoding (UTF-16 by default), discard stale results and release indexes.
3. Share a resolver across scope-aware completion, hover documentation, definition and references.
4. Publish versioned diagnostics. Offer fixes as reviewable edits and reject renames with collisions or ambiguous bindings.
5. In VS Code and Cursor configure LanguageClient with stdio transport and a language selector. In Neovim 0.11+ use `vim.lsp.config` with cmd, filetypes and root_markers and activate via `vim.lsp.enable`. Verify each available client.
6. Test Unicode, CRLF, nested scopes and rapid edits. Compare p95 response time and peak memory across open and close cycles against budgets.
7. To distribute the project server, configure bin and files, test the `npm pack` tarball in a clean install and automate npm publishing on protected tags via OIDC after green CI and authorization.

## Executable reference

In `scripts/` with Node.js 24 and Python 3 run `npm ci --ignore-scripts --no-audit --no-fund` and `npm test`. Start with `node server.cjs --stdio`.
The private example accepts one `let name` or `use name` instruction per line with ASCII identifiers. It reindexes each changed document independently. The test uses a Python client over stdio.

## Delivery

Deliver the server, configuration, per-editor capability matrix and measurements. For a full review or audit, generate a technical report in both `.md` and `.pdf` following project-review-router. In a partial installation, render Markdown to PDF with summary, evidence, severity, actions and limits. Report failures and pending tests.

### Example

Open a document containing `use dog`, request the fix inserting `let dog` and confirm the diagnostic clears and definition targets the new line.

## Related skills

- [compiler-and-transpiler-development](../compiler-and-transpiler-development/SKILL.md)
- [custom-linter-and-static-analysis](../custom-linter-and-static-analysis/SKILL.md)
- [release-versioning-and-publishing](../release-versioning-and-publishing/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
- [debug-adapter-development](../debug-adapter-development/SKILL.md)
- [code-formatter-development](../code-formatter-development/SKILL.md)
- [syntax-highlighting-and-editor-grammars](../syntax-highlighting-and-editor-grammars/SKILL.md)
