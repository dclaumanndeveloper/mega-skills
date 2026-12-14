---
name: lms-course-publishing
description: "Use when publishing, importing, migrating, or validating a course in an LMS such as Moodle or Canvas. Use quando uma trilha pronta precisa ser publicada ou migrada para um LMS."
---

# Publishing and validating courses in an LMS

## Part 1 — Reading and planning

1. Start with the learning path from `course-and-learning-path-design` or the existing course. Inventory modules, files, links, activities, assessments, rubrics, prerequisites, and completion rules. Record weights, scales, attempts, passing scores, and rules for pending work.
2. Identify the LMS, version or instance settings, permissions, and test environment. Consult platform documentation, verify supported formats, and try a sample before converting everything. Consider native backup and restore for compatible transfers, Common Cartridge for content, and QTI for question banks. For SCORM, verify supported versions, progress tracking, and grade passback. Record what must be rebuilt in the destination.
3. Map source to destination and define acceptance criteria. For existing courses, document initial state, rollback owner, and how to restore settings while preserving new submissions. Use synthetic accounts and content-only exports. Inspect packages and attachments for real learner accounts, submissions, grades, and comments.
4. If history is required, keep it accessible at the source or arrange a separate authorized migration with restricted access. Verify learner and activity mapping and reconcile grades, attempts, and progress. Hold publication if any required record is unavailable.

## Part 2 — Implementation and testing

1. Import or configure in a restricted test course. Record the target, package version, and import ID when available. After a timeout, check processing status and compare imported items with the inventory. Retry only after confirming completion and reconciling partial imports, or use a clean test copy.
2. Use learner and instructor test accounts to check visibility, module order, links, attachments, dates, and time zone. Verify keyboard navigation and captions as applicable. Submit and grade an activity and check learner-visible grades and feedback. Test passing, failing, and unmet prerequisites. For SCORM, check launch, resumption, completion, and grade sync according to configuration.
3. Record passes, failures, and pending checks with evidence free of personal data. Fix failures and rerun affected tests. Publish to production only when authorized and acceptance criteria are met. Verify learner access, visibility, and the first activity after publishing. On critical failure, roll back or restrict visibility while preserving generated records.

Deliver the migration map, package version or course ID, test results, and publication status. If no test instance is available, deliver the package or plan with platform checks marked pending.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

To migrate from Google Drive to Moodle, inventory modules, quizzes, and completion rules. Import a sample module in a test instance, check weights and prerequisites as a learner, and publish the remainder only after validation and rollback planning.

## Related skills

- [course-and-learning-path-design](../course-and-learning-path-design/SKILL.md) for structuring paths and modules.
- [learning-credential-issuance](../learning-credential-issuance/SKILL.md) for issuing completion credentials.
- [learning-analytics-and-course-improvement](../learning-analytics-and-course-improvement/SKILL.md) for analyzing outcomes and improving courses.

In a partial installation, apply the equivalent minimum checks and record any pending work.
