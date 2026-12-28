---
name: custom-linter-and-static-analysis
description: "Use when authoring custom linter plugins, AST diagnostics and safe autofixes for project-specific coding rules. Use para criar regras personalizadas de análise estática, plugins de lint e correções automáticas seguras com testes."
---

# Custom linters and static analysis

For a complete translation pipeline that emits executable target code rather than lint diagnostics, use [compiler-and-transpiler-development](../compiler-and-transpiler-development/SKILL.md).

To integrate code analysis and navigation with editors via LSP, use [language-server-development](../language-server-development/SKILL.md).

## Part 1 — Analysis and planning

1. Detect languages, versions, parsers, inherited settings, workspaces, editor, hooks and CI. Run the current linter without fixes and record baseline counts by rule and path. Prefer configuring an existing rule when it covers the requirement.
2. Identify recurring violations and define each rule's contract, valid and invalid examples, scope, severity, justified exceptions, owner and adoption criteria. Separate architectural constraints from style preferences.
3. Select tooling by installed capabilities. Check ESLint parser and flat config. For Biome, verify version support for GritQL plugins and diagnostics. Never promise fixes or type information without support. Use native analyzers for other languages.
4. Decide when an abstract syntax tree (AST) suffices and when to resolve symbols, types, aliases or transitive dependencies. List generated files, ambiguous cases and limitations. Estimate false positives on a reviewed sample.

In **read-only mode**, preserve code and configuration and write only reports. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and testing

1. Implement AST visitors with validated options, stable ID, precise location, explanation and alternative. For layer boundaries, map source and target and test imports, re-exports and dynamic loads within the declared scope.
2. Restrict autofix to local transformations that preserve semantics. Retain comments, scope and side-effect order. For ambiguous API or layer changes, provide diagnostics and a proposal for human review.
3. Test positive and negative cases, aliases, similar names, comments, strings and exceptions. Compare exact output and run fixes twice. Reparse the AST and run consumer builds and tests. Block cycles and conflicting fixes.
4. Configure VS Code, pre-commit hook and CI with matching versions and settings. Avoid rewriting unstaged changes in hooks. Start with warnings, measure cost and false positives and block new violations under the approved policy.
5. For npm plugin distribution, declare compatible linter versions in peerDependencies, document configuration and test the package in a clean project. Use release-versioning-and-publishing for authorized publication. Version severity changes and provide rollback instructions.

## Executable reference

From the skill's scripts folder with Node.js 24, run `npm ci --ignore-scripts` and `npm test`. The private example uses ESLint 10 flat config. It detects static ESM references to @app/db in JS and MJS controllers and normalizes escapes in internal ASCII paths. It does not resolve project aliases, CommonJS or dynamic imports.

## Delivery

Deliver plugin, configuration, tests, coverage matrix and integration instructions. For a full review or audit, generate a technical report in both `.md` and `.pdf` following project-review-router. In a partial installation, apply the above criteria and render Markdown to PDF with summary, evidence, severity, actions and limits. Report failures and pending checks.

### Example

When a controller imports @app/db directly, flag the import and recommend the service layer. Never invent a service or automatically replace a database call.

## Related skills

- [code-refactoring-and-safe-restructuring](../code-refactoring-and-safe-restructuring/SKILL.md)
- [typescript-strict-typing](../typescript-strict-typing/SKILL.md)
- [code-review-and-pr-feedback](../code-review-and-pr-feedback/SKILL.md)
- [release-versioning-and-publishing](../release-versioning-and-publishing/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
- [code-formatter-development](../code-formatter-development/SKILL.md)
