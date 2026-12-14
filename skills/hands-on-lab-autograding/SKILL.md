---
name: hands-on-lab-autograding
description: "Use when a hands-on lab needs automated grading or feedback for code, SQL queries, or notebooks. Use ao automatizar a correção de entregas em laboratórios práticos."
---

# Automated grading for hands-on labs

## Part 1 — Reading and planning

1. Read the task, lab data, and rubric. Map criteria to evidence, points, partial credit, and feedback. Identify criteria requiring human judgment and define a referral path.
2. Define the submission contract, supported formats and runtime, deadlines, disclosed execution limits, and attempt policy. Plan public examples and hidden cases, including equivalent solutions, partial results, and plausible errors.
3. Distinguish learning outcomes, invalid submissions, and infrastructure failures. Record prompt, rubric, data, and grader versions per attempt and identify who can review or correct published grades.

## Part 2 — Implementation and validation

1. Run untrusted code and notebooks in disposable per-attempt isolation. Restrict privileges, network, filesystem, execution time, CPU, memory, and output. Use synthetic data and approved dependencies. Keep credentials, expected results, and hidden tests in the trusted grading component. If isolation is unavailable, hold submissions pending or route to authorized review.
2. Check code behavior and required properties. For SQL, use a disposable database with appropriate permissions and compare values, nulls, and row multiplicity. Enforce ordering only when specified. Run notebooks in a clean kernel with pinned dependencies and verify required outputs without trusting saved results.
3. Score per criterion and explain the next step clearly. Protect hidden tests and limit student-generated output returned to the learner. Record technical state and evidence. Preserve submissions and leave grades pending on infrastructure failure. Count a timeout as a submission failure only if infrastructure is healthy and the disclosed limit is contractual.
4. Identify each grade run by submission and grader version. Reconcile LMS write state before retrying an uncertain publication. Deduplicate events and preserve regrading history. For concurrent or out-of-order attempts, apply the defined grade selection rule in the LMS and verify authorized updates.
5. Test synthetic correct, equivalent, partial, and invalid submissions. Include edge cases, infrastructure timeouts, repeat delivery, and regrading. Verify isolation in test, scoring, learner feedback, and pending versus final grades. Use `learning-assessment-design` to check the rubric and `lms-course-publishing` for LMS validation.

Deliver the criteria-to-check mapping, grader configuration, test cases and results, pending integrations, and referrals for human review.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a SQL lab, grade query results with public and hidden cases, award partial credit by rubric criterion, run in isolation with a time limit, record assignment and grader versions for each attempt, and allow authorized manual regrading.
