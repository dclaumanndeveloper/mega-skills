---
name: documentation-site-and-docs-as-code
description: "Use when building or improving a documentation site kept next to the code: information architecture (tutorials, how-to guides, reference, explanation), tool choice, navigation and search, versioned releases, translations, link and example checks in CI, preview per pull request and publishing (e.g. docs are out of date, nobody finds anything, set up Docusaurus or MkDocs, docs for each release). Use para criar ou melhorar um site de documentação mantido junto ao código: arquitetura de informação (tutoriais, guias práticos, referência, explicação), escolha da ferramenta, navegação e busca, versões por release, traduções, verificação de links e exemplos no CI, pré-visualização por pull request e publicação (p. ex.: documentação desatualizada, ninguém encontra nada, configurar Docusaurus ou MkDocs, documentação de cada release)."
---

# Documentation sites and docs as code

## Part 1 — Reading and assessment

1. Identify the readers, what they need to do, and where they arrive from, such as search, the README, or an error message. Review the existing documentation, repository, generator, CI, and publishing process. Gather available signals such as searches with no results, recurring support questions, and frequently visited pages.
2. Classify each page as a tutorial for learning by doing, a how-to guide for completing a task, a reference for looking up facts, or an explanation for understanding why. Flag pages that mix categories, duplicate content, have no incoming links, or use inconsistent terms.
3. Map how documentation follows the code. Record file locations, approvers, when code changes require documentation updates, how releases map to the site, and which pages are generated or written by hand. Include API, CLI, and configuration references in the inventory.
4. Check site health, including broken links, examples that fail, obsolete commands, pages without owners or review dates, accessibility, performance, and search results for the ten most common queries.
5. Deliver the assessment with evidence, the proposed structure, and acceptance criteria. For audit requests, stop after the report.

## Part 2 — Implementation and validation

1. Reuse the existing tool and repository. For a new site, choose a generator based on confirmed needs such as Markdown, versioning, search, translation, and components, as well as ease of maintenance. Record the reasons. Keep docs in the same repository as the code or automate publishing to a separate repository from the source repository.
2. Organize navigation by content type and reader task. Include a quickstart that reaches a first result, one page per topic, descriptive headings, and links between tutorials, guides, and references. Define a glossary and use consistent project terms on every page.
3. Generate what you can from sources of truth such as API specifications, CLI options, and configuration schemas. Write explanations by hand. Identify generated content and make changes at the source.
4. Version documentation with releases. Publish the current version as the default, retain supported versions, mark older pages, and redirect moved URLs to preserve external links. For translations, specify the source language, scope, how to flag outdated translations, and ownership.
5. Configure search to index the intended versions and languages and review the common queries. Provide page titles, descriptions, search engine metadata, a sitemap, and a helpful 404 page.
6. Use CI to build the site, check internal and external links, run examples and documented commands, check accessibility, and preview each pull request. Require affected docs to be updated with code changes, for example through a PR template and checklist.
7. Assign an owner and review date to each area. Use search and support metrics to prioritize maintenance. Automate publishing and document rollback.
8. Validate in a clean environment. Build the site from scratch, follow the quickstart as a new reader, test common searches, open older versions and other languages, and confirm that a deliberately broken link fails CI.
9. Deliver the structure, configuration, CI and publishing workflows, validation evidence, migration plan, and list of pending pages.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a library with documentation scattered through one large README, create a tutorial, how-to guides, reference generated from the code, and a concepts page. Publish documentation per release, validate links and examples in CI, generate previews for pull requests, and confirm that search returns the right pages for the ten most common questions.

## Related skills

- [technical-documentation-and-maintenance](../technical-documentation-and-maintenance/SKILL.md) for the content and wording of each guide.
- [api-documentation-and-sdks](../api-documentation-and-sdks/SKILL.md) for generating API reference from the contract.
- [api-product-and-developer-portal](../api-product-and-developer-portal/SKILL.md) for the portal of an API offered as a product.
- [course-content-localization](../course-content-localization/SKILL.md) for adapting content across languages and regions.
- [accessibility-audit-and-remediation](../accessibility-audit-and-remediation/SKILL.md) for site accessibility.

In a partial installation, apply the equivalent minimum checks and record any pending work.
