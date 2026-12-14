---
name: datadog-agent-apm-and-monitors
description: "Use when configuring Datadog Agent, APM, correlated logs, or Datadog monitors. Use para configurar Datadog Agent, APM, logs correlacionados ou monitores do Datadog."
---

# Datadog Agent, APM e monitores

## Parte 1 — Leitura e planejamento

Inventarie o site do Datadog, serviços, agentes existentes, runtimes, responsáveis, convenções de tags e limites de custo. Em modo somente leitura, entregue diagnóstico e plano de implantação.

## Parte 2 — Implementação e validação

1. Use instalação suportada do Agent e instrumentação do runtime, reaproveitando rotas para evitar ingestão duplicada. Guarde chaves em um gerenciador de segredos e confira o site e a saída de rede. Padronize tags service, env e version e filtre conteúdo sensível.
2. Verifique a saúde do Agent e a entrega de traces de uma requisição de teste. Correlacione logs e traces, confira a atribuição por serviço e a cardinalidade e ajuste amostragem e retenção ao orçamento.
3. Versione os monitores quando suportado. Configure roteamento, janelas, ausência de dados e recuperação. Teste abertura e resolução com evento controlado e confirme o recebimento. Entregue configuração, evidências e reversão.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Envie uma requisição sintética por dois serviços, encontre trace e logs correlacionados e valide a recuperação de um monitor de teste.

- [microservices-observability](../microservices-observability/SKILL.md)

Em instalação parcial, use verificações equivalentes e registre as pendências.
