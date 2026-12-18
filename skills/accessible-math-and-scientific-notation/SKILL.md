---
name: accessible-math-and-scientific-notation
description: "Use when authoring or repairing accessible math and scientific notation, recovering equations from images, converting LaTeX, MathML and OMML, or checking screen reader math navigation. Use para criar ou corrigir fórmulas matemáticas acessíveis, reconhecer equações por OCR, converter notação científica e validar leitura e navegação com tecnologias assistivas."
---

# Accessible math and scientific notation

To prepare scientific articles and validate JATS XML, use [scientific-article-and-jats-publishing](../scientific-article-and-jats-publishing/SKILL.md).

## Part 1 — Analysis and planning

1. Confirm subject, audience, language, decimal conventions, units, output formats and target application and screen reader combinations. Preserve originals. For new material, record the reference expression and author-supplied assumptions.
2. Inventory inline and display equations, matrices, systems and scientific notation. Record `ID | location | source | representation | barrier | target`. Identify images without equivalents, incorrect symbols, duplicate speech and expressions lacking internal navigation.
3. Prefer editable sources. Gather macros, definitions, numbering and cross-references. Flag ambiguities such as minus versus hyphen, letter O versus zero and subscript versus exponent. Refer uncertainties to the author without guessing.
4. Plan checks by expression type. Include grouping, bounds, matrix dimensions, powers of ten, units and significant figures. Assess mathematical fidelity, appearance and assistive reading separately.

In **read-only mode**, preserve documents and settings. Write only reports with `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. Work on copies. For image-only expressions, apply specialized math OCR with page context. Compare the transcription symbol by symbol against the original. Isolate uncertain passages before conversion or narration.
2. Author or convert between LaTeX, MathML and OMML using tools supporting the requested direction. Preserve editable source and log unsupported constructs. Check numerators, denominators, radical scope, indices, precedence and row and column order. Avoid algebraic simplification during transcription.
3. In HTML, use native MathML or configure accessibility features for the installed MathJax version. Verify each expression is announced once and remains navigable. In EPUB 3, embed MathML in XHTML and declare the `mathml` property on corresponding manifest items. Test in the target reading system.
4. In DOCX, use editable OMML equations. In tagged PDF, check Formula structure, reading order and alternatives required by the profile. If internal navigation is lost, disclose the limitation and also offer a compatible structured version.
5. Write a verbal reading that makes grouping and bounds explicit in the requested language. For narration, generate authorized voice audio and check it against the source. For braille, pass reviewed structure and regional code to the specialist skill. Preserve assessment prompts without disclosing answers.
6. Reopen each output and compare structure against the reference by ID. Inspect magnified rendering and navigate fractions, exponents and matrices with a keyboard and screen reader. Record versions, results, losses and fixes. Repeat affected tests. Mark assistive validation pending if untested.

## Delivery

Deliver editable sources, requested files, textual alternatives, narration when requested and a result matrix by expression and format. Report unavailable conversions and discrepancies requiring specialist review.
For full reviews or audits, generate a technical report in both `.md` and `.pdf` following project-review-router. In a partial installation, render Markdown to PDF with summary, evidence, severity, actions and limitations. Check both files.

### Example

For `(a+b)/c`, verify the numerator contains the entire sum. The reading “the sum of a and b, divided by c” should match the navigable structure.

## Related skills

If a related skill is missing, perform available equivalent checks and record pending items. If the braille code is unsupported, refer transcription to a specialist.

- [braille-and-tactile-graphics-production](../braille-and-tactile-graphics-production/SKILL.md)
- [accessible-course-audit-and-remediation](../accessible-course-audit-and-remediation/SKILL.md)
- [office-document-accessibility-remediation](../office-document-accessibility-remediation/SKILL.md)
- [pdf-accessibility-audit-and-remediation](../pdf-accessibility-audit-and-remediation/SKILL.md)
- [textbook-and-educational-workbook-production](../textbook-and-educational-workbook-production/SKILL.md)
