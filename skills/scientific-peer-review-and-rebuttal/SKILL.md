---
name: scientific-peer-review-and-rebuttal
description: "Use when drafting scientific peer reviews or point-by-point rebuttals and checking revised manuscripts against reviewer comments. Use para elaborar parecer científico, responder aos pareceristas e conferir correções do manuscrito antes da ressubmissão."
---

# Scientific peer review and rebuttal

## Part 1 — Analysis and planning

1. Identify the requested role (reviewer or author), journal, round and version. Before processing confidential content, check rules on AI use and disclosure, confidentiality, anonymity and competing interests. If use is prohibited or unclear, offer only general guidance without inspecting the material.
2. Separate documents by recipient. Never attempt to identify anonymous participants or send materials to external services. Record expertise limits and flag potential conflicts for the responsible human to raise with the editor.
3. As reviewer, compare the claimed contribution with the literature consulted. Check design, sampling, controls, missing data, tests, assumptions, estimates and uncertainty. Compare conclusions with tables, figures and limitations. Identify what could not be verified.
4. As author, preserve the submitted manuscript, decision and comments received. Split compound requests into items with stable IDs by round and reviewer. Separate editorial requirements from suggestions and flag conflicting instructions.
5. Classify issues affecting validity, interpretation or conclusions as major and local clarity or presentation fixes as minor. Justify each rating with location and evidence. Distinguish missing reporting from demonstrated error.

In **read-only mode**, preserve originals and write only reports. Record `Severity | Origin | Evidence | Applicability/Status | Recommended action`.

## Part 2 — Implementation and validation

1. In the reviewer workflow, summarize the contribution, strengths and limitations. Number comments with impact and a verifiable action. Keep confidential observations and recommendations to the editor in a separate file. Do not edit the manuscript or make the editorial decision.
2. In the author workflow, respond point by point. Record `ID | Request | Decision | Rationale | Change | Page/line | Status`. Explain partial agreement or disagreement with evidence. Keep unperformed analyses pending.
3. As author, apply only authorized changes to a versioned copy. Never fabricate results, citations, justifications or approvals. Cross-check changes across methods, numbers, figures, abstract and conclusion. Generate clean and marked-up versions.
4. As author, compare versions against the original. Verify each response against actual edits and refresh page and line references after final pagination, identifying the cited version. Detect duplicate IDs, unanswered requests and unexplained changes.
5. Check anonymity in properties, comments, history and attachments. Exclude confidential editor material from author-facing files. List blockers before resubmission. Require human review and explicit authorization before sending any document.

## Delivery

Deliver the review or response letter with matrix and versions according to role and scope. For a full review or audit, generate a technical report in both `.md` and `.pdf` per recipient following project-review-router. In a partial installation, follow this workflow and render Markdown to PDF with summary, evidence, severity, actions and limits. Check files, confidentiality and generation failures.

### Example

If a reviewer requests a sensitivity analysis that has not been performed, keep the request pending. Cite results only after verifying the analysis and its location in the manuscript.

## Related skills

- [scientific-article-and-jats-publishing](../scientific-article-and-jats-publishing/SKILL.md)
- [systematic-review-and-meta-analysis](../systematic-review-and-meta-analysis/SKILL.md)
- [editorial-governance-and-release-management](../editorial-governance-and-release-management/SKILL.md)
- [exploratory-data-analysis-and-statistics](../exploratory-data-analysis-and-statistics/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
