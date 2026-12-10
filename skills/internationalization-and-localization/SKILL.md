---
name: internationalization-and-localization
description: "Use when adding or auditing internationalization and localization in new or existing applications. Use ao planejar, implementar ou revisar suporte a idiomas e formatos regionais."
---

# Application internationalization and localization

## Part 1 — Reading and planning

1. Review the stack, routes, rendering configuration, and user-facing content sources, including the frontend, API responses, emails, and documents. For existing projects, inventory hard-coded text, concatenated phrases, and environment-dependent formatting. For new projects, use the first workflows to set catalog and formatting conventions.
2. Define supported languages and regions with BCP 47 tags. Document precedence among the route, explicit preference, and browser language, along with the default and fallback chain. Set currency and time zone from business data or user preferences.
3. Assign translation ownership, identify messages that need context, and define how CI verifies keys, variables, and plurals. Prioritize critical journeys and plan a module-by-module migration for existing projects. Preserve URLs and integration contracts.
4. Deliver the inventory, language selection and fallback rules, and acceptance criteria. For audit requests, stop after the report.

## Part 2 — Implementation and testing

1. Reuse the stack's library and conventions. In new projects, configure catalogs and language resolution before adding screens. In existing projects, migrate text by journey while preserving default-language behavior during the transition.
2. Extract complete sentences with stable keys, typed variables, and language-appropriate plural rules. Use internationalization APIs for numbers, currencies, and dates. Keep error codes, monetary values, timestamps, and other API contract data in stable formats.
3. Pass the selected language to each content generator. For server-side rendering, align language selection between server and browser and include it in the cache key or configure response variation. Set the document's language and direction attributes and verify right-to-left layouts when applicable.
4. Test language selection and switching, fallback, missing keys, variable parity, plural rules, long text, currency, time zones, and date boundaries. Check pages, error messages, and notifications across supported languages. Use pseudolocalization to expose hard-coded text and layout problems.
5. Deliver changes, test results, and outstanding translations, with instructions for adding a language and verifying coverage.

### Example

To internationalize a screen, extract text into translation files, format dates, numbers, and currencies by locale, and test one language with longer strings and another with right-to-left writing.

## Related skills

- [frontend-design](../frontend-design/SKILL.md) for interface and responsive layout adjustments.
- [accessibility-audit-and-remediation](../accessibility-audit-and-remediation/SKILL.md) for reviewing document language and accessible content.
- [course-content-localization](../course-content-localization/SKILL.md) for localizing course material.

In a partial installation, apply the equivalent minimum checks and record any pending work.
