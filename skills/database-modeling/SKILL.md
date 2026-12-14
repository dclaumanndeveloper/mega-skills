---
name: database-modeling
description: Use when designing a relational database from requirements, documenting an existing schema, or generating an ER diagram, data dictionary, or database DDL. Use também para modelar banco relacional, documentar esquema existente, gerar diagrama ER, dicionário de dados ou DDL.
---

# Database modeling and diagramming

Identify the scope, the available sources and the DBMS and its version, when known. Use the flow that matches the request. When the request covers both the current state and a proposal, deliver one diagram for each state and describe the changes between them.

## Detect the dialect from the URL

When there is a connection URL for the target database, detect the dialect from the URL scheme, locally and without opening a connection. Ignore the driver suffix for schemes in the `dialect+driver` format. For JDBC URLs, use the prefix after `jdbc:`.

| Scheme or prefix | Dialect |
| --- | --- |
| `postgres:`, `postgresql:`, `jdbc:postgresql:` | PostgreSQL |
| `mysql:`, `jdbc:mysql:` | MySQL |
| `mariadb:`, `jdbc:mariadb:` | MariaDB |
| `sqlite:`, `jdbc:sqlite:` | SQLite |
| `sqlserver:`, `mssql:`, `jdbc:sqlserver:` | SQL Server |
| `oracle:`, `jdbc:oracle:` | Oracle |

If the URL is absent or uses a generic scheme, consult the project's adapter and configuration. If the evidence conflicts or is insufficient, ask for the DBMS before generating dialect-specific SQL. Use the version recorded in the project or in the available metadata for features that depend on it. Record only the dialect and the source of detection in the report. Keep the URL and its credentials confidential.

## Model from requirements

1. Identify entities, business rules, frequent operations and the data lifecycle. Record assumptions and open questions that affect the model.
2. Define attributes, primary keys, foreign keys and minimum and maximum cardinality in both directions. Model N:N relationships with associative tables and define how to prevent duplicates when the rule requires it.
3. Specify types, nullability, default values, uniqueness, constraints and referential actions according to the business rules. Use the expected queries and access paths to justify indexes.

## Document an existing database

1. Use catalog metadata in read mode when access to the requested environment is authorized. Use DDL, structure dumps, migrations and ORM definitions to complement the documentation or when the catalog is unavailable. Record the environment, revision and available sources.
2. Confirm physical constraints in the catalog or in the relevant DDL. When the evidence comes from migrations, identify what they declare and state whether their application in the environment was confirmed. Identify relationships declared only in the ORM or inferred from the code.
3. Derive the cardinalities from the verified constraints. A nullable FK allows zero or one parent per child. Without an additional constraint, the parent can have zero or more children when the FK also allows duplicates. Record divergences between sources and information that remained unconfirmed.

## Deliver and verify

- Generate an entity-relationship diagram in Mermaid with `erDiagram`, the entity names, their keys and the cardinalities. Identify inferred relationships in the legend or in the text. Check consistency with the dictionary and validate the rendering when a renderer is available.
- Include a data dictionary with table, purpose, column, type, nullability, default value, keys and constraints according to the available sources. Document indexes and referential actions when relevant.
- For a new model, include creation SQL when the dialect is defined. Create referenced tables before the FKs, or add the FKs in a later step. If the dialect is still open, deliver the model and state the information needed to generate the SQL. For an existing database, treat the documented DDL and the proposed SQL as distinct artifacts.
- If there is a proposal for an existing database, describe the preconditions and the order of the migration. For constraint changes, identify incompatible records, propose handling for approval and state how to verify the data before applying the constraint. Deliver the SQL as an artifact. Running it on a database requires authorization for that environment.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

The DDL shows that `item.pedido_id` is a nullable FK and allows duplicates. ITEM's primary key is independent. In the current diagram, use `PEDIDO |o..o{ ITEM : agrupa`. Each item can have zero or one order and each order can have zero or more items. If only migrations and the ORM are available, state which sources support the diagram and that the deployed structure remains unverified.

If the proposal makes the link mandatory, use `PEDIDO ||..o{ ITEM : agrupa` in the proposed diagram. Identify items without an order and agree with the owner how to handle them. Verify that every link points to a valid order before applying `NOT NULL`.
