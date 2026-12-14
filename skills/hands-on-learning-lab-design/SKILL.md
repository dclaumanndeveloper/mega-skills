---
name: hands-on-learning-lab-design
description: "Use when a course needs a hands-on lab with a reproducible starter project, notebook, or sample database. Use ao criar ou revisar laboratórios práticos com ambiente reproduzível."
---

# Designing hands-on course labs

## Part 1 — Reading and planning

1. Define an observable objective, task, and expected deliverable or demonstration. Specify prerequisites, time estimates, available tools, and assessed properties. Give learners a scenario and success criteria that accept equivalent solutions.
2. Choose a starter project, notebook, or local database as appropriate. Document initial state, supported platforms and versions, dependencies, hardware, and connectivity. Use synthetic data for representative and edge cases.
3. Define what to prepare, verify, reset, and remove. Isolate lab resources and credentials from personal and project resources. For shared services or databases, use activity-specific names and connections and verify the target before any reset.

## Part 2 — Implementation and validation

1. Version starter files, dependencies, and sample data. Document installation, readiness checks, execution, submission, and common troubleshooting. Separate learner instructions from grading materials by audience.
2. Make setup repeatable. Before resetting, verify resource ownership with a marker or manifest. For databases use restricted credentials and verify database identity on the same connection used to restore data. If the target is ambiguous, preserve data and explain how to correct configuration. Document discarded state and how to save work. On collision, choose an unused address or name or stop setup.
3. Verify results and properties against the learning objective. For SQL, compare expected values and row multiplicity and require order only when specified. Use `learning-assessment-design` for scoring or rubrics. Test a correct solution, an equivalent alternative, and a plausible wrong answer.
4. Run as a learner in a clean environment without the author's files, credentials, or caches. Test installation, seed data, execution, saving, reset after edits, and rerun. Simulate setup failure and recovery. Use disposable resources to check that a reset targeting a non-lab resource leaves its data intact. Record tested profiles and limitations.

Deliver learner instructions, starter environment or files, sample data, validation criteria, reset steps, completed tests, and pending scenarios.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a REST API lab, provide a one-command starter project, a local database with fictional data, an observable task to create and list an order, a 40-minute estimate, reset instructions, and a self-check test.

## Related skills

- [workshop-and-live-training-facilitation](../workshop-and-live-training-facilitation/SKILL.md) for facilitating labs live.

In a partial installation, apply the equivalent minimum checks and record any pending work.
