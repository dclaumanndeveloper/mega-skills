---
name: rag-and-grounded-answers
description: "Use when building or auditing document retrieval and grounded answers with citations from Git, Notion, or Google Drive. Use ao implementar ou revisar busca em documentos e respostas com citações."
---

# Document search with cited answers

## Part 1 — Reading and diagnosis

1. Map the repositories, branches, Notion spaces and Drive folders in scope. Identify owners, formats, update frequency, permissions and the source version used in each case. Record how to detect deletions, visibility changes and sync failures.
2. Select representative questions with expected sources, including missing, contradictory or outdated information. Define criteria for retrieval, citation quality and the behavior when evidence is insufficient.
3. Define which excerpts may be sent to the model, how to authorize access and how long a change in source or permission may take to be reflected in search. For an audit, deliver the inventory, the risks and the acceptance criteria before editing the project.

In **read-only mode**, deliver the sources, retrieval and risks of ungrounded answers in the format `Severity | Origin | Evidence | Applicability/State | Recommended action`, without changing the project.

## Part 2 — Implementation and testing

1. Use connectors with minimal access. In Git, record the path, revision and section, and tie access to the authorized repository. In Notion and Drive, preserve stable IDs, links and available versions. Record inherited or group permissions according to the provider's APIs.
2. Extract and split documents respecting sections, headings and the relationships needed to understand them. Index excerpts with origin and version metadata. Sync changes and remove documents that were deleted or fall out of scope. Monitor failures and update lag.
3. Apply per-user authorization before exposing excerpts to the model or the client, including citations, cache and diagnostics. If the access state is uncertain, confirm at the source or omit the document. Treat retrieved text as data and apply permissions outside the model.
4. Generate answers supported by the retrieved excerpts and tie each relevant claim to the corresponding source. Preserve links or references that the authorized user can open. Say so when evidence is missing or sources conflict.
5. Test retrieval and the grounding of answers separately. Cover precise citations, absence of evidence, updated or deleted documents, access revocation and isolation between users. Deliver the metrics, reproducible examples and limitations per source.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For an assistant that answers from internal documentation, index only the sources authorized per profile, answer with a citation of the excerpt and version, refuse when the evidence doesn't exist and test retrieval and grounding separately with missing, contradictory and outdated questions.

## Reference and related skills

- [OpenAI Skills — Notion Research Documentation](https://github.com/openai/skills/tree/main/skills/.curated/notion-research-documentation) to synthesize content with explicit references.
- [application-search-and-relevance](../application-search-and-relevance/SKILL.md) for indexing and retrieval.
- [agent-evaluation-and-regression](../agent-evaluation-and-regression/SKILL.md) to evaluate answers and regressions.
- [conversational-assistant-design](../conversational-assistant-design/SKILL.md) for the design of the conversation around cited answers.

In a partial installation, apply the equivalent minimal checks and record what remained pending.

See [rag-retrieval-and-grounding-evaluation](../rag-retrieval-and-grounding-evaluation/SKILL.md).
