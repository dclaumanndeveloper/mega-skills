---
name: orm-schema-remediation
description: Use when implementing fixes from an orm-schema-validation report covering ORM mappings, missing or pending migrations, and physical database schema drift. Use também para corrigir divergências de mapeamento ORM, migrations pendentes e drift no banco de dados.
---

# ORM schema remediation

Use the `orm-schema-validation` report. Implement code and migration changes supported by evidence. Record local validation and checks that depend on a specific environment.

## 1. Confirm each discrepancy

- Record the report revision and current revision. Confirm service, ORM and version, data source, dialect, schema, and environment through project configuration. Protect credentials and preserve local changes.
- Compare the mappings with version-controlled migration history and, when authorized, read applied migration history and the physical catalog. Record the date of any dump used as physical evidence. If evidence is missing, request the relevant artifact and proceed with independent findings.
- Determine the desired state from business rules, recorded decisions, and application contracts. Record conflicts that require a business decision and preserve the underlying data pending resolution.

## 2. Implement the appropriate fix

| Confirmed situation | Action |
| --- | --- |
| Incorrect mapping | Correct models or configuration according to the schema contract. Verify affected consumers. |
| Intended change with no migration | Follow the project workflow to generate a migration and review its DDL for the detected dialect. |
| A pending migration explains the discrepancy | Reuse the existing migration. Verify prerequisites and record execution order. |
| The catalog diverges from applied history | Investigate manual changes, partial failure, and incorrect targets. If repair is needed, preserve applied history and prepare a correction compatible with verified starting states. |
| Intentional, already fixed, or unsupported by evidence | Record the status and evidence or pending verification. |

- Before imposing constraints or converting types, identify incompatible existing data. Use a confirmed rule to backfill or transform values. Defer dependent steps while the rule is undecided.
- When app versions coexist, plan the order of code changes, data preparation, and constraints. Account for concurrent writes, locks, dialect-specific transaction support, failure recovery, and rollback. Use steps compatible with intermediate states.
- Generate artifacts in the repository. Run migrations in an isolated test database when available. Before applying them to a shared database, confirm authorization for the environment and verify prerequisites against that target.

## 3. Verify and deliver

- Review the diff and run ORM validation and relevant tests. Where possible, test migrations from both an empty database and a representative prior state. Verify resulting catalog and history using the `orm-schema-validation` procedure.
- Summarize each finding with its cause, change, files, and validation evidence. Record prerequisites, rollout order, recovery strategy, and pending checks per environment. Distinguish repository changes from migrations actually applied.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

A column still accepts nulls and its `NOT NULL` migration is pending. Reuse the migration. Check for nulls, confirm the backfill rule, and ensure the app stops writing nulls during the transition. Test the sequence in an isolated database and document remaining checks for the target environment.
