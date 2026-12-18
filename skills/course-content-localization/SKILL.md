---
name: course-content-localization
description: "Use when adapting a course, learning path, or training materials to other languages and regions, including terminology, examples, assessments, and LMS delivery. Use para adaptar cursos, trilhas e materiais de treinamento a outros idiomas e regiões: terminologia, exemplos, avaliações e entrega no LMS."
---

# Course content localization

This skill covers **instructional content**. See `../internationalization-and-localization/SKILL.md` for software localization, `../video-localization-and-dubbing/SKILL.md` for video localization, and `../lms-course-publishing/SKILL.md` for LMS publishing.

To compare translations across documents and review terminology with MQM, use [translation-quality-and-terminology-audit](../translation-quality-and-terminology-audit/SKILL.md).

## Part 1 — Reading and assessment

1. Define each version's language, region, audience, priority, and adaptation level, such as faithful translation, cultural adaptation, or new regional material. Inventory text, slides, assessments, examples, images with text, video, audio, documents, links, certificates, and metadata.
2. Identify context-dependent examples, cases, currencies, units, dates, names, laws, standards, tools, jokes, cultural references, and regional accessibility requirements.
3. Review existing glossaries and terminology, technical and instructional reviewers, translation tools, costs, deadlines, and how source updates reach localized versions.

In **read-only mode**, deliver the inventory by language and a matrix using `Material | Adaptation needed | Risk | Owner`. Record findings using `Severity | Source | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Create a glossary and style guide per language for technical terms, tool names, tone, and how to address learners. Apply them throughout. Keep text separate from layout and media so localization can proceed without rebuilding the course.
2. Translate and adapt with a reviewer fluent in the language and knowledgeable about the subject. Localize examples, assessments, and references while preserving learning objectives. Verify that assessment difficulty, correct answers, and clues remain equivalent. Follow grading criteria from `../learning-assessment-design/SKILL.md`.
3. Localize images with text, captions, transcripts, dates, number formats, and reading direction. See `../video-localization-and-dubbing/SKILL.md` for video and `../accessible-course-audit-and-remediation/SKILL.md` for accessibility.
4. Version source content, track differences, and update translations from those differences. Record the last sync date by language and notify learners when a version is outdated.
5. Validate each LMS version with test accounts. Check links, media, scoring, certificates, interface language, and learner language selection. Have a native reviewer read it end to end, check that assessments behave as in the source, and monitor feedback and results by language.

## Deliverables

Deliver localized materials, glossary and style guide, sync history by language, LMS validation evidence, and maintenance plan. Report languages, materials, and audiences still awaiting review.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a Spanish course, translate using the glossary, replace examples tied to local law, preserve assessment difficulty, localize video captions, and verify the complete course in the LMS with a test account.

In a partial installation, apply the equivalent minimum checks and record any pending work.
