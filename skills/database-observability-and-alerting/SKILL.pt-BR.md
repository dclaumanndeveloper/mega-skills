---
name: database-observability-and-alerting
description: "Use when setting up continuous database monitoring for connection waits, locks, query latency, replica lag, storage, and alerts. Use para configurar coleta contínua e alertas de bancos sobre conexões, bloqueios, latência, replicação e capacidade."
---

# Observabilidade e alertas de bancos de dados

## Parte 1 — Leitura e planejamento

1. Inventarie motores, versões, provedores, papéis de primário e réplica, pools e telemetria existente. Confirme quais sinais estão disponíveis e suas janelas, amostragem e atraso. Registre a linha de base e os responsáveis pelas cargas críticas.
2. Diferencie espera no pool da aplicação, saturação do servidor e execução da consulta. Relacione conexões, bloqueios, latência, atraso de réplica, crescimento de disco e saúde da coleta a ações de plantão. Em modo somente leitura, entregue a matriz de cobertura e o plano.

## Parte 2 — Implementação e validação

1. Reutilize métricas do provedor ou instale um exporter compatível com privilégios mínimos de leitura. Limite frequência e escopo das consultas e meça a sobrecarga. Use impressões digitais normalizadas de consultas quando disponíveis e exclua literais, credenciais e parâmetros sensíveis. Registre sinais indisponíveis.
2. Monte painéis por cluster lógico, papel e ambiente. Mostre espera no pool junto de conexões ativas, latência de execução, contenção, atraso de réplica e margem de armazenamento. Distinga ausência de métricas e falhas de coleta de uma carga ociosa.
3. Configure alertas com base em limites operacionais e na linha de base. Defina janelas sustentadas, tratamento de ausência e recuperação e vincule um procedimento operacional. Use [database-performance-optimization](../database-performance-optimization/SKILL.md) para diagnóstico direcionado.
4. Ensaie saturação do pool, contenção por bloqueios e interrupção da coleta em ambiente isolado. Verifique entrega e recuperação dos alertas, atribuição dos sinais e sobrecarga. Entregue configuração, painéis, procedimentos e evidências.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Sature um pool em homologação. Confirme que o alerta aponta a espera por conexão e que o painel mostra se ainda existem conexões disponíveis no banco.

Em instalação parcial, use verificações equivalentes de banco e registre as validações pendentes.
