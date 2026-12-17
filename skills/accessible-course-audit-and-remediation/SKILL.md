---
name: accessible-course-audit-and-remediation
description: "Use when a digital course, LMS assessment, PDF, or training video needs an accessibility review or presents a barrier for learners using assistive technologies. Use ao auditar ou corrigir a acessibilidade de cursos digitais."
---

# Digital course accessibility

To adapt documents into plain language or Easy Read and test comprehension, use [plain-language-and-easy-read-production](../plain-language-and-easy-read-production/SKILL.md).

For braille transcription and tactile graphics, use [braille-and-tactile-graphics-production](../braille-and-tactile-graphics-production/SKILL.md).

To audit and repair the accessibility structure of an existing PDF, use [pdf-accessibility-audit-and-remediation](../pdf-accessibility-audit-and-remediation/SKILL.md).

To audit and fix accessibility barriers in existing Office files, use [office-document-accessibility-remediation](../office-document-accessibility-remediation/SKILL.md).

To recover, convert and validate accessible equation structure, use [accessible-math-and-scientific-notation](../accessible-math-and-scientific-notation/SKILL.md).

For augmentative and alternative communication boards and visual schedules, use [augmentative-and-alternative-communication](../augmentative-and-alternative-communication/SKILL.md).

## Part 1 — Reading and assessment

1. Inventory pages, attachments, videos, assessments, and external tools. Map enrollment, material access, submission, grade lookup, and completion. Identify course version, roles, and whether fixes belong in course content, the LMS theme, or the vendor's product.
2. Use [WCAG 2.2](https://www.w3.org/TR/WCAG22/) for applicable level A and AA criteria. Combine automated and manual checks with a learner account. Record browser, assistive technology, and scope. Navigate with keyboard and screen reader. Check visible, unobscured focus, navigation order, keyboard traps, and focus return after dialogs or embedded components. Test zoom, reflow, contrast, headings, control names, instructions, and errors.
3. Verify readable PDF text, language, tags, reading order, images, tables, and form fields. For video, verify keyboard controls, caption accuracy and synchronization, speaker labels, meaningful sounds, and access to essential visual information. For assessments, verify timer accommodations, expiry, preserving answers on resumption, submission, scores, grades, and feedback.
4. Record location, reproduction steps, impact, applicable criterion, evidence, and owner per finding. Prioritize barriers blocking mandatory steps. Document sample coverage and pending checks. Automated scans alone are insufficient to establish conformance.

## Part 2 — Implementation and validation

1. Fix issues in a test copy. Use `accessibility-audit-and-remediation` for web components and `accessible-media-production` for descriptive captions and audio description. Fix PDFs at the source where possible. Review OCR for scanned materials and verify structure, reading order, and equivalent content, including any HTML version.
2. Fix external tool configuration or report reproducible evidence to the vendor. For a mandatory step with a barrier, provide an equivalent accessible route before publication and verify that it is discoverable before learners reach the barrier. Preserve the assessment objectives, time accommodations, scoring, feedback, and completion effects. Keep the affected route pending until equivalence is verified.
3. Rerun affected journeys as a learner with keyboard and screen reader, including attachments, embedded tools, submissions, and results. Check permissions, dates, grades, and completion with `lms-course-publishing`. Preserve submissions, attempts, and academic history in active cohorts.

Deliver the scope, findings, fixes, retest evidence, and pending checks. Limit conformance claims to criteria and journeys actually assessed.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a module with uncaptioned videos and an image-only scanned PDF, record each barrier, correct captions and alternative text, provide a PDF with selectable text, and verify it with a screen reader.

In a partial installation, apply the equivalent minimum checks and record what is pending.
