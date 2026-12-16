---
name: learning-assessment-design
description: "Use when creating or reviewing quizzes, practical assessments, question banks, answer keys, or scoring rubrics for a course. Use ao criar ou revisar avaliações educacionais e critérios de correção."
---

# Designing and validating learning assessments

For children’s activity books and coloring pages, use [childrens-activity-and-coloring-books](../childrens-activity-and-coloring-books/SKILL.md).

## Part 1 — Reading and planning

1. Identify learners, observable objectives, and the assessment's purpose. Distinguish prior-knowledge diagnosis, practice with feedback, and pass decisions. Record duration, permitted resources, attempts, accommodations, and LMS delivery requirements.
2. Map objectives to expected evidence, item or activity types, weights, and scoring criteria. Use application tasks for objectives that require doing, diagnosing, or justifying. In reviews, flag uncovered objectives, ambiguous or redundant items, and demands unrelated to the assessed competency.
3. Define pass rules with the instructional owner or applicable policy before delivery. Record minimum score, essential criteria, rounding, partial credit, and blank-response handling. Mark unresolved values as proposals. Define when learners receive grades, feedback, and answer keys.

## Part 2 — Implementation and validation

1. Write clear instructions, items, conditions, deliverables, and point values. For objective items, verify choices and prepare an annotated key. For open responses, describe observable performance levels and partial-credit examples. Accept equivalent approaches that demonstrate the competency. Keep learner and grading materials separate.
2. Take the assessment from the learner view and test synthetic correct, alternative, partial, blank, and cutoff-adjacent responses. Check weights, total points, rounding, pass results, and feedback clarity. Verify timing, accessibility, and allowed resources under representative conditions.
3. Have multiple graders independently score the same reference responses when applicable. Compare per-criterion scores and pass decisions, refine descriptors, document when to involve a third grader, and recalibrate with new responses. Record calibration as pending if actual consistency remains unverified.
4. For LMS delivery, use `lms-course-publishing` to test scoring, attempts, submission, and feedback release, and `accessible-course-audit-and-remediation` to verify accessibility. Confirm that shuffling options preserves the answer key. In an active assessment, preserve records and apply the grade review policy to every attempt affected by an invalid item.

Deliver the assessment matrix, learner version, versioned key or rubric, pass rules, and test results. For pass decisions, hold release while grading discrepancies remain unresolved or scoring and accessibility checks are incomplete. Deliver the draft with outstanding checks documented.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a security module assessment, map each objective to evidence and weight. Use a practical scenario for a diagnostic objective, define the minimum score and essential criteria in advance, and have two people test the assessment before delivery.

## Related skills

- [assessment-integrity-and-academic-honesty](../assessment-integrity-and-academic-honesty/SKILL.md) for assessment integrity.
- [hands-on-lab-autograding](../hands-on-lab-autograding/SKILL.md) for automated grading of practical labs.
- [learning-feedback-and-remediation](../learning-feedback-and-remediation/SKILL.md) for feedback and remediation after assessment.

In a partial installation, apply the equivalent minimum checks and record any pending work.
