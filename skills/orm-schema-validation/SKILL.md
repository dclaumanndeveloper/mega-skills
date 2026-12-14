---
name: orm-schema-validation
description: Use when validating ORM models, checking database migrations, or investigating schema drift between an application and a relational database. Use também para validar modelos ORM, conferir migrations e auditar divergências de esquema no banco.
---

# ORM schema validation

Detect the ORMs and validate the schema of each service or module. Deliver a report with evidence, impact and limitations. Use read operations and local checks appropriate to the installed version.

## 1. Detect the ORM and scope

- Inspect manifests, lockfiles, configurations, models and migration directories. Cross-check dependencies with the configuration and the use in code to confirm which ORMs are active. Identify the resolved versions when available.
- In monorepos, repeat the detection per service. Include all schemas, datasources or database aliases within scope. Tie each to the corresponding models, migration history, dialect and environment. Record ambiguous links.
- For ORMs with different conventions, follow the documentation for the detected version. Protect credentials and record only environment and connection identifiers that can be disclosed.

| ORM or integration | Common evidence |
| --- | --- |
| Prisma | Prisma dependencies, `prisma.config.*`, schema files and configured migrations |
| TypeORM | The `typeorm` dependency, DataSources, entities and migrations |
| Django | The Django dependency, installed apps, models, migrations and database aliases |
| SQLAlchemy and Alembic | Mapped models, metadata, Alembic configuration and revisions |
| Eloquent | Laravel or Illuminate dependencies, models, database configuration and migrations |
| Entity Framework Core | EF Core references, DbContext classes, migrations and snapshots |

## 2. Compare the sources

1. Validate the configuration and the mapping with the ORM's local features. Compare the models with the state expected after the migrations, including manual SQL and objects managed outside the ORM. Distinguish physical constraints, ORM rules and default values applied by the application. A model validator or a missing-migration detector checks only the corresponding step.
2. When there is authorized access, query the catalog and the migration history in read mode. Compare the catalog with the state expected for the migrations actually applied. Treat pending migrations as version differences. Record catalog changes that the applied history does not explain as physical divergences. If the history is incomplete, state the uncertainty.
3. Compare mapped physical names, tables, columns, types, precision, nullability, default values, keys, referential actions, uniqueness and indexes. Consider dialect equivalences. Classify differences as intentional when there is evidence of the decision.
4. When only a dump is available, tie the comparison to the dump's date and environment. If the physical schema is unavailable, complete the local comparison and mark the database verification as pending. Keep the validation in read mode. Tools that sync the schema, apply migrations or need to write to a helper database are outside this flow.

## 3. Deliver the report

Start with the code revision, the ORMs detected, the scope per service and the sources verified. Report each divergence in the minimal schema `Severity | Origin | Evidence | Applicability/State | Recommended action`, detailing the service, environment, schema, object, expected value and observed value. State the checks run and what remained pending, without changing models or generating migrations.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

A Prisma service has two schemas and the staging dump shows a missing column. Verify which file and history correspond to the column's schema. If the migration that adds the column is pending, record the difference as a pending migration. If the history indicates it was applied and the catalog still lacks the column, record the physical divergence and cite both pieces of evidence. Without evidence from the production environment, record the comparison for staging only.

## Related skills

- [database-modeling](../database-modeling/SKILL.md) to model the database before validating the ORM.
- [dotnet-csharp-development](../dotnet-csharp-development/SKILL.md) for Entity Framework Core and other .NET data-access practice.

In a partial installation, apply the equivalent minimal checks and record what remained pending.
