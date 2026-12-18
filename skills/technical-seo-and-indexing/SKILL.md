---
name: technical-seo-and-indexing
description: "Use when auditing technical SEO, implementing indexation controls, or validating site migrations. Use ao auditar rastreamento e indexação ou implementar SEO técnico em sites novos e existentes."
---

# Technical SEO and site indexing

To review freshness across a published archive and prioritize batch updates, use [content-freshness-and-decay-audit](../content-freshness-and-decay-audit/SKILL.md).

To transfer an editorial archive between CMS platforms and validate the result, use [cms-content-migration-and-validation](../cms-content-migration-and-validation/SKILL.md).

## Part 1 — Reading and planning

1. Review routes, rendering, metadata, and deployment. For existing sites, inventory templates and sample public, private, multilingual, paginated, and filtered URLs. For new sites, inventory planned routes.
2. Define canonical URLs, indexing intent, and metadata sources by group. Check HTTP responses, redirects, internal links, robots.txt, sitemaps, meta robots, X-Robots-Tag, and initial and rendered HTML.
3. When Search Console data is available, compare indexing intent with the search engine's observed state. Record the URL, evidence, impact, and proposed fix. For migrations, map old URLs to equivalent destinations.
4. Deliver a prioritized report and acceptance criteria by template. For audits, stop after the report.

## Part 2 — Implementation and testing

1. Reuse the stack's tools for metadata, absolute canonical URLs, and structured data consistent with visible content. Verify hreflang destinations and reciprocal links for equivalent localized pages.
2. Generate sitemaps from public, canonical, indexable URLs with successful responses. Use robots.txt to guide crawlers. Keep noindex directives accessible to crawlers for public pages that should stay out of the index. Require authentication for private pages and restricted environments.
3. Apply permanent redirects to equivalent destinations in permanent migrations and update internal links and sitemaps. Return 404 or 410 according to site policy for removed content without a replacement.
4. Test representative URLs by template in a test environment. Verify status codes, canonicals, directives, rendered HTML, and structured data. Check for redirect loops and chains and cover critical pages with regression tests.
5. Deliver changes, evidence, and outstanding checks. After authorized deployment, verify published signals and report indexing states that still require recrawling.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Before migrating a site, map old URLs to new ones, configure permanent redirects, verify robots directives, sitemaps, and canonicals, and monitor indexing after cutover.

## Related skills

- [frontend-performance-optimization](../frontend-performance-optimization/SKILL.md) for performance and Core Web Vitals.
- [internationalization-and-localization](../internationalization-and-localization/SKILL.md) for language and locale strategy.
- [editorial-content-production](../editorial-content-production/SKILL.md) for producing indexable content.
- [conversion-optimization-and-landing-pages](../conversion-optimization-and-landing-pages/SKILL.md) for converting organic search traffic.

In a partial installation, apply the equivalent minimum checks and record any pending work.
