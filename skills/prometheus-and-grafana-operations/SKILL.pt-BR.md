---
name: prometheus-and-grafana-operations
description: "Use when operating Prometheus scrape targets, PromQL rules, and provisioned Grafana dashboards. Use para operar coleta Prometheus, regras PromQL e painéis Grafana provisionados."
---

# Operação de Prometheus e Grafana

## Parte 1 — Leitura e planejamento

Inventarie alvos, descoberta, segurança do transporte, métricas, cardinalidade, consumidores de painéis e responsáveis. Defina intervalos de coleta, atualidade e requisitos de alertas. Em modo somente leitura, entregue o plano de coleta e painéis.

## Parte 2 — Implementação e validação

1. Configure descoberta, credenciais restritas e TLS quando aplicável. Revise relabeling e confira alvos ativos, descartados e com falha. Defina retenção e capacidade com base na ingestão observada. Padronize rótulos de serviço e ambiente.
2. Versione regras PromQL de gravação e alerta. Use janelas adequadas, preserve denominadores e trate reinícios de contadores e séries ausentes. Valide configuração e regras com promtool e teste séries normais, ausentes e com falhas.
3. Provisione fontes de dados e painéis JSON do Grafana com UIDs estáveis e variáveis por ambiente. Confira consultas com amostras reais. Distinga falha de coleta, ausência de tráfego e alvo fora da configuração. Entregue configuração, evidências e reversão.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Interrompa a coleta de um alvo em homologação e confirme que o painel e o alerta diferem do caso de um serviço sem requisições.

- [microservices-observability](../microservices-observability/SKILL.md)

Em instalação parcial, use verificações equivalentes e registre as pendências.

Consulte [loki-and-tempo-operations](../loki-and-tempo-operations/SKILL.md).
