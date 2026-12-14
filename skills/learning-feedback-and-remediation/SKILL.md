---
name: learning-feedback-and-remediation
description: "Use when assessment results call for actionable learner feedback, targeted practice, or a follow-up assessment of the same competency. Use ao elaborar feedback educacional e planos de recuperação."
---

# Learner feedback and remediation plans

## Part 1 — Reading and assessment

1. Gather objectives, assessment version, rubric, available responses, and remediation policy. Confirm who receives feedback, deadlines, accommodations, and how a new attempt can affect grades.
2. Tie each finding to response evidence and a rubric criterion. Distinguish conceptual mistakes, execution mistakes, and insufficient evidence. Check for access or submission failures, ambiguous items, incorrect keys, and disclosed solutions. Treat missing submissions as unassessed until verified. Route assessment defects to the owner before attributing difficulty to the learner.
3. Prioritize gaps that prevent progress. Use aggregate patterns for class review under privacy rules. Restrict individual responses and feedback to authorized recipients, and use synthetic examples in shared materials.

## Part 2 — Implementation and validation

1. Write feedback for the assessed criterion. State what the learner demonstrated, what to change, and a concrete next action. If the response cannot support a diagnosis, propose a short activity that gathers evidence.
2. Distribute practice using spaced repetition and active recall. For each objective, plan guided practice, independent work, a deadline, and evidence of progress. Create a new task using different context or data to assess the same competency with comparable demand, criteria, and conditions. Use `learning-assessment-design` to review the rubric and test sample responses. Preserve accommodations and check that practice and feedback do not reveal the new task's solution.
3. Test the LMS workflow with synthetic accounts when a test instance is available. Verify recipients, feedback release, permissions, deadlines, submission, and recording the new attempt. Preserve prior attempts and grades. Before authorized changes, simulate grading under current policy and check exceptions such as a lower retake grade or duplicate events. Verify applied changes and retain an audit record. For submission failure or a compromised item, suspend automatic grade updates, record the incident, identify affected attempts, and consistently apply the owner's decision.
4. Compare initial and new evidence by criterion. Record demonstrated skills, further practice needed, and remaining gaps in evidence. Keep remediation pending until the follow-up activity occurs.

Deliver the evidence-based assessment, feedback, practice plan, reassessment and criteria. Record completed checks and pending decisions about attempts or grades.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If 60% of a class misses SQL joins, distinguish conceptual and execution errors, give each learner feedback tied to the rubric, assign three progressively harder exercises for the gap, and assess the same competency with an equivalent task one week later.

## Related skills

- [ai-course-tutor-design](../ai-course-tutor-design/SKILL.md) for designing AI tutors that support learners.

In a partial installation, apply the equivalent minimum checks and record any pending work.
