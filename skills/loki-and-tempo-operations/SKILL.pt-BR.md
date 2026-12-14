---
name: loki-and-tempo-operations
description: "Use when operating Grafana Loki and Tempo for log and trace ingestion, retention, queries, and incident correlation. Use para operar Grafana Loki e Tempo, configurar ingestão e retenção, consultar sinais e correlacionar logs e traces."
---

# Operação de Loki e Tempo

## Parte 1 — Leitura e planejamento

1. Inventarie versões de Loki e Tempo, ingestão, volume, consultas, armazenamento, retenção e limites entre locatários. Identifique as consultas de plantão que precisam funcionar e combine metas de atualidade e recuperação.
2. Mapeie fontes do Grafana, serviços e campos de correlação. Defina quais rótulos de baixa cardinalidade entram no Loki e quais campos ficam em metadados estruturados ou no conteúdo do log. Em modo somente leitura, entregue diagnóstico, desenho e critérios de validação.

## Parte 2 — Implementação e validação

1. Configure os backends com ingestão e consultas autenticadas, isolamento de ambientes, armazenamento compatível e retenção explícita. Confira o ciclo de vida dos objetos considerando compactação e retenção de cada backend. Use [opentelemetry-collector-configuration](../opentelemetry-collector-configuration/SKILL.md) para coleta e exportação.
2. Alinhe rótulos do Loki e atributos de recurso do Tempo para serviço e ambiente. Mantenha IDs de trace e requisição fora dos rótulos indexados do Loki. Provisione as fontes no Grafana com identificadores estáveis e links entre logs e traces. Valide consultas LogQL e TraceQL com filtros e janelas delimitadas.
3. Monitore erros de ingestão, limites, falhas de acesso ao armazenamento, latência de consulta e descarte de sinais. Ensaie interrupção de armazenamento ou ingestão em homologação, confira perda e recuperação e valide retenção sem apagar dados de produção. Confira isolamento com contas e dados de teste.
4. Entregue configuração, exemplos de consulta e correlação, procedimentos de retenção e recuperação e evidências.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Gere uma falha sintética em homologação, encontre o log no Loki e abra o trace no Tempo pelo Grafana. Confirme a atribuição ao serviço correto e que outro locatário não consegue consultar os sinais.

Em instalação parcial, aplique verificações equivalentes de coleta e registre as integrações pendentes.
