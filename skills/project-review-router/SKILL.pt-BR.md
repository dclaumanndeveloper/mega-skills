---
name: project-review-router
description: Use when routing a project review, selecting and ordering skills by stack and review phase (pre-PR, pre-release, security/data audit, hybrid monorepo), or orchestrating a multi-skill audit. Use também para rotear revisão de projeto, selecionar e ordenar skills por stack ou fase (pré-PR, pré-release, auditoria de segurança e dados, monorepo híbrido).
---

# Roteador de revisão de projetos

Detecte a stack, o escopo e a fase do pedido para selecionar e ordenar o menor conjunto de skills aplicáveis antes de executar a revisão.

**Modo de execução:** em pedidos de revisão ou auditoria, permaneça em modo somente leitura (sem editar arquivos, alterar CI, fazer deploy ou executar mudanças no ambiente) e entregue apenas diagnóstico e plano priorizado. Avance para modo implementação somente quando o pedido autorizar alterações explicitamente.

## 1. Detectar stack, escopo e fase

- Inspecione manifestos, lockfiles, ORMs, `Dockerfile`/Compose, workflows de CI, gateways, brokers e código de IA para mapear todos os ecossistemas ativos (JS/TS, Python, Go, Java/.NET, Docker, bancos e filas). Em monorepos híbridos, inventarie cada app, serviço e pacote separadamente.
- Classifique a fase e o objetivo: **pré-PR**, **pré-release**, **auditoria de segurança e dados**, **monorepo híbrido / revisão ampla** ou **implementação/correção** (apenas se autorizada explicitamente).

## 2. Selecionar e ordenar por perfil

| Perfil | Ordem base de skills |
| --- | --- |
| Pré-PR | [cybersecurity-review](../cybersecurity-review/SKILL.md) -> [api-contract-compatibility](../api-contract-compatibility/SKILL.md) -> [orm-schema-validation](../orm-schema-validation/SKILL.md) (se houver ORM/migrations) -> [automated-regression-testing](../automated-regression-testing/SKILL.md) |
| Pré-release | [cybersecurity-review](../cybersecurity-review/SKILL.md) -> [secrets-and-credential-management](../secrets-and-credential-management/SKILL.md) -> [ci-cd-workflow-hardening](../ci-cd-workflow-hardening/SKILL.md) -> [sbom-and-artifact-provenance](../sbom-and-artifact-provenance/SKILL.md) -> [vulnerability-status-and-vex](../vulnerability-status-and-vex/SKILL.md) -> [dependency-license-compliance](../dependency-license-compliance/SKILL.md) -> [zero-downtime-schema-migrations](../zero-downtime-schema-migrations/SKILL.md) -> [api-contract-compatibility](../api-contract-compatibility/SKILL.md) -> [release-readiness-review](../release-readiness-review/SKILL.md) |
| Auditoria de segurança e dados | [cybersecurity-review](../cybersecurity-review/SKILL.md) -> [injection-and-ssrf-prevention](../injection-and-ssrf-prevention/SKILL.md) -> [defensive-red-team](../defensive-red-team/SKILL.md) -> [secrets-and-credential-management](../secrets-and-credential-management/SKILL.md) -> [orm-schema-validation](../orm-schema-validation/SKILL.md) -> [data-retention-lifecycle](../data-retention-lifecycle/SKILL.md) -> [privacy-rights-and-consent-management](../privacy-rights-and-consent-management/SKILL.md) (se houver dados pessoais) -> [security-testing-automation](../security-testing-automation/SKILL.md) (para avaliar a cobertura de testes de segurança no CI) |
| Monorepo híbrido / revisão ampla | Aplique o perfil da fase a todos os ecossistemas detectados e adicione por componente ativo: filas/webhooks ([idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md), [rate-limiting-and-backpressure](../rate-limiting-and-backpressure/SKILL.md)), containers ([docker-compose-performance](../docker-compose-performance/SKILL.md)), frontend ([accessibility-audit-and-remediation](../accessibility-audit-and-remediation/SKILL.md), [frontend-performance-optimization](../frontend-performance-optimization/SKILL.md)), banco/cache ([database-performance-optimization](../database-performance-optimization/SKILL.md), [cache-strategy-and-invalidation](../cache-strategy-and-invalidation/SKILL.md)), web ([web-end-to-end-testing](../web-end-to-end-testing/SKILL.md)), GraphQL ([graphql-api-design-and-security](../graphql-api-design-and-security/SKILL.md)), gRPC ([grpc-and-protobuf-development](../grpc-and-protobuf-development/SKILL.md)), mobile ([mobile-app-security](../mobile-app-security/SKILL.md)), funções serverless ([serverless-architecture](../serverless-architecture/SKILL.md)), múltiplas regiões ([multi-region-architecture](../multi-region-architecture/SKILL.md)), serviços de backend ([application-error-handling](../application-error-handling/SKILL.md), [application-profiling](../application-profiling/SKILL.md)), hosts, runtimes e imagens base ([host-and-runtime-patch-management](../host-and-runtime-patch-management/SKILL.md)), cargas em cluster ([kubernetes-operations](../kubernetes-operations/SKILL.md)), borda e gateway ([api-gateway-and-edge-routing](../api-gateway-and-edge-routing/SKILL.md)), apps Electron/Tauri ou extensões de navegador ([desktop-and-browser-extension-development](../desktop-and-browser-extension-development/SKILL.md)), apps desktop nativos ([native-desktop-application-development](../native-desktop-application-development/SKILL.md), [desktop-application-security](../desktop-application-security/SKILL.md)), corridas e deadlocks ([concurrency-and-race-condition-diagnosis](../concurrency-and-race-condition-diagnosis/SKILL.md)), migração para a nuvem ([cloud-migration-planning](../cloud-migration-planning/SKILL.md)), SSO corporativo ([enterprise-sso-and-user-provisioning](../enterprise-sso-and-user-provisioning/SKILL.md)), auditoria de conformidade ([security-compliance-controls-and-evidence](../security-compliance-controls-and-evidence/SKILL.md)), dívida técnica ([technical-debt-assessment-and-prioritization](../technical-debt-assessment-and-prioritization/SKILL.md)) ou IA ([ai-system-improvement](../ai-system-improvement/SKILL.md), [llm-output-safety-guardrails](../llm-output-safety-guardrails/SKILL.md), [vector-search-and-embedding-indexes](../vector-search-and-embedding-indexes/SKILL.md) para índices vetoriais e [annotation-and-label-quality](../annotation-and-label-quality/SKILL.md) para conjuntos rotulados). |

- Pule skills cujo componente não exista no projeto e registre o motivo. Skills de educação e de produção de mídia não fazem parte dos perfis de revisão de software; acione-as diretamente. Após aprovação explícita para corrigir, encaminhe para [cybersecurity-remediation](../cybersecurity-remediation/SKILL.md) ou [orm-schema-remediation](../orm-schema-remediation/SKILL.md).
- Em instalações parciais, se alguma skill irmã referenciada não estiver instalada localmente, aplique a verificação mínima equivalente da etapa e registre o que ficou fora de escopo ou pendente em vez de falhar.

## 3. Consolidar e entregar

- Execute as skills selecionadas na ordem definida respeitando o modo somente leitura. Consolide e deduplique achados no esquema mínimo `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.
- Entregue stack detectada por serviço, perfil aplicado, skills executadas, puladas ou substituídas por verificação mínima, pendências offline ou de ambiente e plano de remediação priorizado.

### Relatório de revisão ou auditoria completa

Em uma revisão ou auditoria completa do projeto, inclusive em revisões amplas com vários perfis, entregue o relatório consolidado em `<relatorio>.md` e `<relatorio>.pdf`. Use o Markdown como fonte do PDF para manter evidências, estados e ações recomendadas consistentes. Em modo somente leitura, grave apenas os artefatos do relatório no local de saída indicado. Na ausência de um destino indicado, grave fora da árvore de código auditada.

1. Abra com o título do projeto, data, branch ou revisão analisada e escopo. Inclua um aviso de confidencialidade quando aplicável. Apresente um resumo executivo, uma tabela de contagem por severidade e as prioridades de correção.
2. Apresente os achados priorizados em blocos identificados. Inclua severidade, ID, título, skill de origem, evidência técnica com referência ao arquivo ou à fonte, estado da verificação e seus limites e ação recomendada. Quando houver achados anteriores, diferencie os novos dos que continuam abertos e indique quais foram revalidados. Se houver base de comparação, registre mudanças relevantes e pontos fortes verificados.
3. Encerre com as skills usadas, verificações executadas ou puladas, limites de cobertura e plano de correção priorizado. Use layout A4 compacto com seções bem identificadas, evidências legíveis, severidade em texto e cabeçalhos de tabela repetidos. Aplique `references/technical-audit.css` seguindo o roteiro em `references/technical-audit.md` ou use um renderizador local equivalente.
4. Abra o PDF ou inspecione as páginas renderizadas, verifique a legibilidade e a integridade das tabelas e dos achados e entregue links para os dois arquivos. Se a renderização falhar, tente outra ferramenta disponível e informe que o PDF ficou pendente caso o bloqueio persista.

### Exemplo

Em um monorepo com Next.js, FastAPI, Prisma, RabbitMQ e Docker Compose em revisão pré-release somente leitura, selecione o perfil **Pré-release** acrescido de `idempotency-and-reconciliation` e `docker-compose-performance`, audite os lockfiles JS e Python e entregue o diagnóstico consolidado sem editar código.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
