---
name: translation-quality-and-terminology-audit
description: "Use when auditing translation quality across multilingual documents with MQM, correcting terminology or maintaining XLIFF translations, TMX memories and TBX glossaries. Use para auditar e corrigir traduções, comparar original e tradução, verificar consistência terminológica e manter glossários e memórias de tradução."
---

# Translation quality and terminology audit

## Part 1 — Analysis and planning

1. Preserve originals. Identify matching revisions, domain, audience and authorized adaptations. Detect languages from metadata and text samples, verify regional variants and record discrepancies. Flag uncertain short or mixed-language passages for confirmation.
2. Use a compatible parser for each format. Align segments by ID, key, context and version. Record splits and merges. Separate omissions, additions and version conflicts. Without a reliable source, restrict assessment to fluency and internal consistency.
3. Gather approved glossaries, style guides and memories. Set precedence by domain and language. Compare the same concept across files while accounting for inflections, homonyms, context and permitted regional variants.
4. Define an MQM (Multidimensional Quality Metrics) profile with categories, severities, weights, counting unit and repetition policy. Record coverage by language. For scores, disclose the formula and denominator. Compare only assessments with equivalent criteria and samples.
5. Record file, segment, language pair, category, impact, minimal evidence and proposal per ID. Distinguish automatic flags from confirmed errors. Prioritize reversed meaning, negations, obligations, hazards and incorrect values.

In **read-only mode**, write only reports. Preserve translations, glossaries and memories. Use `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Compare meaning and register in context across neighboring segments. Interpret numbers, dates, currencies and units by locale. Check value, scale, time zone and precision before flagging differences. Do not convert currencies or resolve ambiguities without an approved reference.
2. Propose AI-assisted corrections on versioned copies using authorized tools. Do not send confidential content to external services without permission. Refer ambiguities and critical passages to bilingual domain reviewers. Keep unapproved suggestions separate.
3. In XLIFF, preserve IDs, inline codes and locked segments. In PO, retain context, source text and target plural forms. In JSON and YAML, preserve keys, types, escaping and structure. Check variable names, types and multiplicity and validate all applicable ICU branches for each locale.
4. Create or update the TBX glossary by concept with definition, domain, language, source and preferred or discouraged terms. Export only approved pairs with context and provenance to TMX. Preserve distinct translations for different senses. Never silently overwrite conflicts.
5. Reimport outputs into target tools, validate schema and syntax and compare with originals. Test variable substitution, plurals and markup rendering. Investigate unintended changes and provide batch rollback.
6. Repeat the audit on the same set. Report counts by category, severity and language, distinguishing corrected, new and outstanding findings. Document sampling limits and missing human reviews.

## Delivery

Deliver requested edits, glossary, memory and change history as scoped. For reviews or audits, generate a technical report in both `.md` and `.pdf` following project-review-router, including in read-only mode.
In a partial installation, render Markdown to PDF with summary, severity, segment evidence, actions and limitations. Verify both files and disclose failures.

### Example

If “must not exceed 1,500 mg” becomes “deve exceder 1.500 mg” in Brazilian Portuguese, flag the missing negation. The thousands separator change preserves the value.

## Related skills

- [internationalization-and-localization](../internationalization-and-localization/SKILL.md)
- [course-content-localization](../course-content-localization/SKILL.md)
- [video-localization-and-dubbing](../video-localization-and-dubbing/SKILL.md)
- [editorial-content-production](../editorial-content-production/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
