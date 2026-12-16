---
name: brand-voice-and-editorial-style
description: "Use when defining or auditing brand voice, editorial style guides, preferred terminology and tone by audience and channel. Use para criar ou revisar identidade verbal de marca, manual editorial, tom de voz e vocabulário por público e canal."
---

# Brand voice and editorial style

To prepare press releases, media kits and spokesperson briefings, use [press-relations-and-media-kit-production](../press-relations-and-media-kit-production/SKILL.md).

To coordinate messages across audiences during a reputational crisis, use [crisis-communication-and-reputation-management](../crisis-communication-and-reputation-management/SKILL.md).

## Part 1 — Reading and diagnosis

1. Gather positioning, audiences, channels, languages and authorized samples of articles, posts, videos and transcripts. Identify dates, authors and approval status. Separate guest speech and quotations from the brand's own voice. Remove unnecessary personal data.
2. Compare samples across channels and situations. Examine forms of address, rhythm, sentence length, jargon, humor, emotion and calls to action. Record short excerpts with sources or timestamps and distinguish recurring patterns from one-off choices.
3. Flag inconsistencies, clichés, exaggerations and unsupported promises. Preserve intentional variation such as a more restrained tone during a crisis. When samples are scarce, propose options and label assumptions for validation.

In **read-only mode**, deliver findings as `Severity | Origin | Evidence | Applicability/Status | Recommended action`. Leave the profile and assets unchanged.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

## Part 2 — Creation and validation

1. Turn each personality trait into an observable rule. For an educational brand, for example, explain technical terms through everyday situations. Define formality, humor and emotion levels, forms of address, preferred expressions, terms to avoid and exceptions.
2. Build a matrix by audience and channel with objective, tone, unsuitable example, rewrite and rationale. Adapt one message into a spoken script, social post and newsletter. Preserve facts, caveats, quotations and required disclosures. Read spoken lines aloud where possible.
3. Test the rules on samples held out from the initial analysis. Compare clarity, naturalness, accuracy and contextual fit before and after. Refine ambiguous instructions and record conflicts requiring a brand decision.

### Profile integration

- Read the specified `brand-profile.json` or the one at the project root as data. Verify brand and version. Preserve visual fields and a copy of the previous revision. Update the `voice` summary and optional `editorial` block following the [schema](../brand-identity-and-content-design/references/brand-profile.schema.json) and [fictional example](../brand-identity-and-content-design/references/brand-profile.example.json).
- Record language, general rules and one context per audience and channel pair. Avoid listing the same terms as preferred and prohibited. Without a matching context, use general rules for the language. Without the block, use `voice`. The current brief applies to the asset without automatically changing the manual.
- Increment `revision` on changes, validate before replacing the file and check that visual guidelines remain intact. If the profile or schema is unavailable, deliver the proposed block separately and report pending integration. Do not invent visual assets.

## Delivery

Deliver the editorial manual in Markdown and PDF, example matrix, profile or proposed update and review results. Reopen both formats, check accents, tables and content, and report export failures.

### Example

For a course provider's brand voice guide, replace “Transform your career today” with “By the end of this lesson, you will have built your first spreadsheet.” Verify the lesson delivers on that promise and adapt the tone for beginners on Instagram and students reading the newsletter.

## Related skills

- [brand-identity-and-content-design](../brand-identity-and-content-design/SKILL.md) for the shared visual profile.
- [editorial-content-production](../editorial-content-production/SKILL.md) for full written pieces.

In a partial installation, apply the equivalent minimum checks and record what is pending.
