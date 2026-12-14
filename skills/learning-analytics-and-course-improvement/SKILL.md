---
name: learning-analytics-and-course-improvement
description: "Use when a published course needs a review of completion, participation, assessment outcomes, or learner feedback. Use quando houver dúvidas sobre abandono, dificuldades por módulo ou resultados após uma revisão do curso."
---

# Learning analytics and course improvement

## Part 1 — Reading and assessment

1. Define the instructional question, course version, cohorts, and available LMS sources. Prefer authorized aggregate data. Restrict access to individual records used to deduplicate events or verify attempts and keep them out of shared reports. Record sources, filters, and extraction date.
2. Define numerator, denominator, completion event, eligibility, and observation window before calculating each metric. For 14-day completion, include only eligible learners with 14 full days of observation and count those who completed within the window. Separate immature enrollments and document withdrawals, transfers, and test accounts.
3. Check missing data, duplicates, grade sync, and LMS rule changes. Compare cohorts at equivalent times since enrollment or module release using compatible criteria. Report sample sizes, counts, and rates where permitted. Consider calendar, cohort composition, and instrumentation changes. Mark unsupported comparisons inconclusive.
4. Cross-check the module funnel with attempts, submissions, and aggregate feedback. Distinguish evidence from hypotheses and prioritize by instructional impact and available evidence. Apply privacy policy before sharing. Aggregate or suppress small groups and verify totals, filters, overlapping slices, and exports cannot reveal suppressed counts. Share only reviewed results with authorized audiences.

## Part 2 — Implementation and validation

1. For each prioritized change, define the hypothesis, affected material, primary metric, evaluation window, and success criterion. Choose a guardrail metric, such as final activity performance when simplifying an exercise.
2. Revise lessons, exercises, or prerequisites in a versioned copy. Use `course-and-learning-path-design` for sequencing and `lms-course-publishing` for LMS testing with test accounts. Preserve active-cohort submissions and grades. Validate links, navigation, rubrics, and progress rules before authorized publication.
3. Compare versions with equivalent cohort criteria and observation windows. Record composition, concurrent changes, and sample size. In observational comparisons, report associations and alternative explanations. When observation is ongoing, set a reassessment date and mark results pending.

Deliver aggregate findings, implemented or proposed changes, measurement plan, and available results. State whether evidence supports keeping, adjusting, or rolling back the revision.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

If most learners leave in module three, compare module completion and performance, review feedback, propose splitting the module, and measure the outcome in the next cohort.
