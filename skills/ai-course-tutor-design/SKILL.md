---
name: ai-course-tutor-design
description: "Use when designing or reviewing an AI tutor that answers questions about a course, gives practice hints, or supports learners during a course. Use ao criar ou avaliar um tutor de IA para cursos."
---

# Designing and validating AI course tutors

## Part 1 — Reading and planning

1. Identify learners, objectives, editions, and cohorts. Define the tutor's role in lessons, free practice, and assessments. Agree with the instructional owner on permitted help in each context. For active assessments, use LMS state or authorized configuration. If state is uncertain, give general guidance and refer to the instructor as needed.
2. Catalog approved sources by version, module, section, and authorized audience. Keep answer keys, private rubrics, and instructor materials out of learner indexes. Assign source ownership and retirement procedures, and identify necessary learner data. Test with synthetic cases and restrict access to and retention of records under project policy.
3. Define acceptance criteria for correctness, learning support, citation quality, and adherence to help rules. Include ambiguous questions, missing material, and conflicting sources. Specify what the tutor can resolve and when to hand off to an instructor.

## Part 2 — Implementation and validation

1. Reuse the course environment and filter retrieval by course, version, and permission before passing material to the model. Recheck current permissions before reusing cached answers, citations, links, or history. Invalidate caches after revocation or changes in course, role, or edition. If restricted material enters the learner index, suspend the affected source, remove documents and derived copies, and retest retrieval before restoring it. Treat retrieved content as information and take tutor rules from authorized configuration.
2. Cite the supporting lesson, section, or page. For conflicts, use the assigned edition. Ask for clarification if the edition or essential context cannot be established. If materials do not support an answer, state the limitation and offer a next step. During free practice, give progressive hints and ask learners to explain their reasoning. During active assessments, follow policy and provide only permitted conceptual review that leaves the solution to the learner.
3. Test in a validation environment using learner and instructor roles. Cover questions with known sources, outdated references, conflicting editions, unsupported claims, and active assessment answer-key requests. Verify that citations support answers and learners can access them. Verify separation of cohorts and private sources across retrieval, responses, links, stored answers, and conversations resumed after role or cohort changes.
4. Record passing and pending cases with example answers and tutor and source versions. Fix and retest failures before learner access. Hold release if tests reveal unauthorized source access or disclosure of active assessment answers until the affected flow is fixed and retested.

Deliver the source map, help policy, tutor configuration or proposal, and test results. Use `learning-feedback-and-remediation` to plan further practice when there is sufficient evidence of difficulty.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a SQL course, limit retrieval to approved sources for the current module and keep answer keys out of learner indexes. Give progressively stronger hints instead of assessed answers and test ambiguous questions, out-of-scope questions, and answer-key requests.

## Related skills

- [conversational-assistant-design](../conversational-assistant-design/SKILL.md) for dialogue flow and human handoff.

In a partial installation, apply the equivalent minimum checks and record any pending work.
