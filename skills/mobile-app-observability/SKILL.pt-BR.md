---
name: mobile-app-observability
description: "Use when monitoring mobile app startup, hangs, network transitions, and journey performance across releases and device cohorts. Use para monitorar inicialização, travamentos, mudanças de rede e desempenho de jornadas móveis por versão e faixa de aparelho."
---

# Observabilidade de aplicativos móveis

## Parte 1 — Leitura e planejamento

1. Identifique sistemas e aparelhos suportados, canais de distribuição, instrumentação e relatórios de plataforma como Android vitals ou MetricKit. Mapeie aberturas a frio e a quente, sinais de responsividade, mudanças de rede e jornadas críticas. Registre definição, denominador, disponibilidade e atraso de cada sinal.
2. Defina grupos por versão, sistema e faixa de aparelho, amostra mínima, consentimento, privacidade e limites de sobrecarga. Em modo somente leitura, entregue a linha de base, a matriz de sinais e o plano de instrumentação.

## Parte 2 — Implementação e validação

1. Reutilize SDK compatível e relatórios da plataforma. Meça marcos de inicialização e tempos de jornadas separadamente. Registre ANRs no Android e travamentos no iOS conforme as definições da plataforma, sem misturar denominadores diferentes. Use [sentry-error-monitoring-and-triage](../sentry-error-monitoring-and-triage/SKILL.md) para captura de crashes e símbolos de depuração.
2. Anexe metadados limitados de build, faixa de aparelho, sistema e estado da rede. Limite a fila local e as retentativas conforme consentimento e retenção. Verifique deduplicação na reconexão e remova URLs sensíveis ou payloads antes da coleta. Considere eventos atrasados e ausentes.
3. Compare grupos equivalentes nas etapas de distribuição e acompanhe percentis de abertura, travamentos e falhas de jornada junto às taxas de crashes. Defina amostra mínima e critérios de escalonamento. Teste em aparelhos físicos representativos e simule perda e troca de conexão. Entregue instrumentação, painéis, limites de coleta e evidências.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Distribua uma versão a um grupo de teste e confirme que o painel mostra a piora na abertura em aparelhos de entrada mesmo com a taxa de crashes estável.

Em instalação parcial, use verificações equivalentes de releases e crashes e registre as pendências.
