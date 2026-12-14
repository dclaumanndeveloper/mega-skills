---
name: dotnet-csharp-development
description: "Use when building, reviewing, or fixing .NET and C# applications: solution layout, nullable reference types, async code, dependency injection, configuration, EF Core usage, analyzers, and dotnet build and test (e.g. ASP.NET Core API, NullReferenceException, deadlock in async code, .csproj warnings). Use para construir, revisar ou corrigir aplicações .NET e C#: estrutura da solução, tipos de referência anuláveis, código assíncrono, injeção de dependência, configuração, uso do EF Core, analisadores e dotnet build e test (p. ex.: API ASP.NET Core, NullReferenceException, deadlock em código async, avisos no .csproj)."
---

# Desenvolvimento .NET e C#

Esta skill trata das **práticas específicas de .NET**. Use [rest-api-design](../rest-api-design/SKILL.md) para contratos de API, [orm-schema-validation](../orm-schema-validation/SKILL.md) para divergência entre entidades e banco, [database-migration](../database-migration/SKILL.md) para mudanças de esquema e [application-error-handling](../application-error-handling/SKILL.md) para o desenho de erros.

## Parte 1 — Leitura e planejamento

1. Identifique os frameworks e o SDK (`global.json`, `TargetFramework`), os tipos de projeto (web, worker, biblioteca, testes), a estrutura da solução e as configurações compartilhadas, como `Directory.Build.props` e `Directory.Packages.props`. Confira o status de suporte de cada versão do framework.
2. Rode `dotnet build` e `dotnet test` antes de alterar qualquer coisa. Registre os avisos, os testes que falham e quais analisadores e opções `Nullable` e `TreatWarningsAsErrors` estão ativos.
3. Mapeie a composição: o host builder, os registros e tempos de vida dos serviços (singleton, scoped, transient), as fontes de configuração e classes de opções, o log e onde `DbContext` e `HttpClient` são criados.
4. Procure defeitos comuns: bloqueio em tarefas (`.Result`, `.Wait()`), `async void`, ausência de `CancellationToken`, serviço scoped capturado por singleton, `new HttpClient()` por requisição, consultas sem rastreamento ou com carregamento tardio que causam N+1, objetos descartados e segredos em `appsettings.json`.

Em **modo somente leitura**, entregue os achados no esquema `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada` e deixe o código intacto.

## Parte 2 — Implementação e validação

1. Habilite tipos de referência anuláveis e os analisadores no nível do projeto e corrija os avisos em lotes pequenos, por camada. Prefira modelos que impeçam estados inválidos (records, membros `required`, enums ou formas discriminadas) a supressões.
2. Torne a E/S assíncrona de ponta a ponta, repasse o `CancellationToken` da requisição e evite chamadas bloqueantes. Use `IHttpClientFactory` ou clientes tipados com timeouts e políticas de resiliência.
3. Registre as dependências com os tempos de vida corretos e valide o contêiner na inicialização em desenvolvimento (`ValidateScopes`, `ValidateOnBuild`). Vincule a configuração a classes de opções validadas e mantenha segredos em user secrets, variáveis de ambiente ou um cofre.
4. No EF Core, projete só os dados necessários, use `AsNoTracking` nas leituras, evite N+1 com includes explícitos ou projeções e revise o SQL gerado nos caminhos quentes. Mantenha as migrações revisadas e reversíveis.
5. Adicione testes unitários para a lógica de domínio e testes de integração com o host real (`WebApplicationFactory`) e dependências descartáveis. Rode `dotnet format --verify-no-changes`, `dotnet build -warnaserror` e `dotnet test` no CI e liste com regularidade os pacotes vulneráveis e desatualizados em execuções separadas (`dotnet list package --vulnerable` e depois `--outdated`; SDKs mais novos chamam o comando de `dotnet package list`).
6. Verifique a mudança executando o build e os testes e exercitando o endpoint ou job alterado. Informe qualquer verificação que não pôde ser executada.

## Entrega

Entregue as mudanças com a saída do build e dos testes, as configurações habilitadas (nullable, analisadores, avisos como erros), a lista de riscos e supressões que permanecem e as versões exigidas de SDK ou runtime.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Um serviço ASP.NET Core lança `NullReferenceException` sob carga e às vezes trava. Habilite as anotações de nulidade para expor os caminhos sem verificação, troque as chamadas `.Result` por `await` com token de cancelamento, mova o `new HttpClient()` por requisição para `IHttpClientFactory` e adicione um teste de integração que reproduza a requisição com falha.

## Skills relacionadas

- [rest-api-design](../rest-api-design/SKILL.md) para o contrato HTTP do serviço.
- [orm-schema-validation](../orm-schema-validation/SKILL.md) para conferir os modelos do EF Core com o banco.
- [application-error-handling](../application-error-handling/SKILL.md) para exceções, detalhes de problema e fronteiras de erro.
- [dependency-update-automation](../dependency-update-automation/SKILL.md) para manter os pacotes NuGet atualizados.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
