---
name: rag-retrieval-and-grounding-evaluation
description: "Use when evaluating RAG retrieval, answer grounding, citation accuracy, or abstention with an offline benchmark. Use para avaliar recuperação, fundamentação, citações ou abstenção em RAG com uma suíte reproduzível."
---

# RAG retrieval and grounding evaluation

## Part 1 — Review and planning

1. Version the evaluation corpus, query set, access context and expected source passages. Include answerable, ambiguous, unsupported and restricted-source queries. Keep evaluation cases separate from tuning. Define applicable metrics and thresholds per cohort.
2. Before changing the pipeline, record baseline retrieval, answer, citation, and abstention outcomes. In read-only mode, deliver the benchmark design and identified gaps.

## Part 2 — Implementation and validation

1. Capture ranked authorized passages with document and passage identifiers. Measure recall at K and, when relevance grades exist, ranking quality. Check access filtering before evidence is passed to generation.
2. Evaluate claims against retrieved passages and verify that citations identify the specific supporting content. Test when the expected evidence is withheld or irrelevant. Measure correct abstention and unnecessary refusal separately. Use calibrated human checks for a sample of automated judgments.
3. Compare baseline and candidate with the same corpus, access context, test cases and metrics. Use known relevant passages as a diagnostic control to distinguish retrieval from generation failures. Deliver versioned cases, per-stage results, regression criteria and gaps.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

Compare two chunking configurations on the same questions and verify whether each incorrect answer came from missing evidence or a claim unsupported by retrieved text.

- [agent-evaluation-and-regression](../agent-evaluation-and-regression/SKILL.md)

In a partial installation, use equivalent checks and record pending items.
