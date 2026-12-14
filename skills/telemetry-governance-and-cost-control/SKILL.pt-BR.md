---
name: telemetry-governance-and-cost-control
description: "Use when attributing observability spend or changing telemetry ingestion, cardinality, sampling, and retention budgets. Use para atribuir custos de observabilidade ou ajustar orçamento de ingestão, cardinalidade, amostragem e retenção."
---

# Governança e custo de telemetria

## Parte 1 — Leitura e planejamento

Inventarie sinais, responsáveis, ambientes, dimensões de cobrança e retenção. Concilie volume com janelas de faturamento e diferencie custo atribuído, estimado e sem atribuição. Identifique sinais exigidos por SLOs, investigação e retenção obrigatória. Em modo somente leitura, entregue a referência e o plano priorizado.

## Parte 2 — Implementação e validação

1. Atribua consumo com rótulos estáveis de serviço e ambiente e encontre os maiores contribuintes. Defina orçamentos e alertas por responsável. Confira cobrança por amostras, séries, bytes, armazenamento e consultas quando aplicável.
2. Experimente mudanças em atributos ruidosos, filtros, amostragem ou retenção com exceções revisadas para sinais protegidos. Diferencie estimativas de cobranças observadas. Preserve denominadores dos SLOs e valide acesso às evidências em incidentes representativos antes de ampliar.
3. Compare janelas equivalentes antes e depois, incluindo atrasos de cobrança e custos deslocados. Verifique alertas e cobertura de consultas, documente critérios de reversão e entregue atribuição, economia, lacunas e evidências.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Remova parâmetros de consulta ilimitados dos rótulos de métricas e compare as séries cobradas, verificando que o SLO de disponibilidade ainda usa a contagem completa de requisições.

- [microservices-observability](../microservices-observability/SKILL.md)

Em instalação parcial, use verificações equivalentes e registre as pendências.
