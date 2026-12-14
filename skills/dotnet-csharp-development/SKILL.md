---
name: dotnet-csharp-development
description: "Use when building, reviewing, or fixing .NET and C# applications: solution layout, nullable reference types, async code, dependency injection, configuration, EF Core usage, analyzers, and dotnet build and test (e.g. ASP.NET Core API, NullReferenceException, deadlock in async code, .csproj warnings). Use para construir, revisar ou corrigir aplicações .NET e C#: estrutura da solução, tipos de referência anuláveis, código assíncrono, injeção de dependência, configuração, uso do EF Core, analisadores e dotnet build e test (p. ex.: API ASP.NET Core, NullReferenceException, deadlock em código async, avisos no .csproj)."
---

# .NET and C# development

This skill covers **.NET-specific practice**. Use [rest-api-design](../rest-api-design/SKILL.md) for API contracts, [orm-schema-validation](../orm-schema-validation/SKILL.md) for entity-to-database drift, [database-migration](../database-migration/SKILL.md) for schema changes, and [application-error-handling](../application-error-handling/SKILL.md) for error design.

## Part 1 — Reading and planning

1. Identify the target frameworks and SDK (`global.json`, `TargetFramework`), project types (web, worker, library, test), solution layout, and shared build settings such as `Directory.Build.props` and `Directory.Packages.props`. Check the support status of each framework version.
2. Run `dotnet build` and `dotnet test` before changing anything. Record warnings, failing tests, and which analyzers and `Nullable` and `TreatWarningsAsErrors` settings are active.
3. Map composition: the host builder, service registrations and lifetimes (singleton, scoped, transient), configuration sources and options classes, logging, and where `DbContext` and `HttpClient` are created.
4. Look for common defects: blocking on tasks (`.Result`, `.Wait()`), `async void`, missing `CancellationToken`, scoped services captured by singletons, `new HttpClient()` per request, untracked or lazy-loaded queries causing N+1, disposed objects, and secrets in `appsettings.json`.

In **read-only mode**, deliver findings as `Severity | Source | Evidence | Applicability/Status | Recommended action` and leave the code untouched.

## Part 2 — Implementation and validation

1. Enable nullable reference types and the analyzers at the project level, and fix warnings in small batches by layer. Prefer models that make invalid states unrepresentable (records, required members, enums or discriminated shapes) over suppressions.
2. Make I/O asynchronous end to end, pass `CancellationToken` from the request, and avoid blocking calls. Use `IHttpClientFactory` or typed clients with timeouts and resilience policies.
3. Register dependencies with the correct lifetimes and validate the container at startup in development (`ValidateScopes`, `ValidateOnBuild`). Bind configuration to validated options classes and keep secrets in user secrets, environment variables, or a vault.
4. With EF Core, project to the data you need, use `AsNoTracking` for reads, avoid N+1 with explicit includes or projections, and review the SQL generated for hot paths. Keep migrations reviewed and reversible.
5. Add unit tests for domain logic and integration tests that use the real host (`WebApplicationFactory`) with disposable dependencies. Run `dotnet format --verify-no-changes`, `dotnet build -warnaserror`, and `dotnet test` in CI, and regularly list vulnerable and outdated packages in separate runs (`dotnet list package --vulnerable`, then `--outdated`; newer SDKs name the command `dotnet package list`).
6. Verify the change by running the build and tests, and exercise the changed endpoint or job. Report any check that could not run.

## Deliverables

Deliver the changes with the build and test output, the settings enabled (nullable, analyzers, warnings as errors), a list of risks and suppressions that remain, and notes on required SDK or runtime versions.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

An ASP.NET Core service throws `NullReferenceException` under load and sometimes hangs. Enable nullable annotations to surface the unchecked paths, replace `.Result` calls with `await` and a cancellation token, move a per-request `new HttpClient()` to `IHttpClientFactory`, and add an integration test that reproduces the failing request.

## Related skills

- [rest-api-design](../rest-api-design/SKILL.md) for the HTTP contract of the service.
- [orm-schema-validation](../orm-schema-validation/SKILL.md) for checking EF Core models against the database.
- [application-error-handling](../application-error-handling/SKILL.md) for exceptions, problem details, and error boundaries.
- [dependency-update-automation](../dependency-update-automation/SKILL.md) for keeping NuGet packages current.

In a partial installation, apply the equivalent minimum checks and record any pending work.
