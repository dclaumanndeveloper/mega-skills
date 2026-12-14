---
name: workload-failure-isolation
description: "Use when workloads contend for shared resources and a critical flow needs isolation from saturation or dependency failures. Use ao projetar bulkheads entre cargas de trabalho."
---

# Isolamento de falhas entre cargas de trabalho

## Parte 1 — Leitura e diagnóstico

1. Identifique as jornadas críticas e as cargas que competem com elas. Trace filas, executores, pools de conexão e recursos compartilhados nas dependências. Inclua limites por réplica e globais, como CPU, I/O, conexões, locks e cotas do provedor.
2. Meça a referência por jornada em condições normais e de pico. Defina a vazão mínima, a latência e o limite de erros da jornada protegida. Identifique onde a espera ou a falha se propaga e qual recurso precisa de reserva, teto ou isolamento físico.
3. Defina como cada classe será identificada e o que ocorrerá quando sua capacidade acabar. Considere atraso, rejeição ou degradação compatível com o contrato. Defina um teto global que caiba na capacidade medida da dependência e critérios para reavaliar a reserva. Em modo somente leitura, entregue o mapa e o plano de validação.

## Parte 2 — Implementação e validação

1. Separe filas, executores ou pools no ponto de contenção identificado. Reserve capacidade para a jornada crítica e limite o consumo das demais. Valide o orçamento agregado após escalonamento e deploys com versões simultâneas. Se a mesma dependência continuar compartilhando CPU, I/O ou locks, imponha limites também nessa camada ou use um recurso isolado conforme a necessidade.
2. Use classificação confiável no ponto de entrada. Preserve a classe em tarefas assíncronas e aplique o limite antes de adquirir o recurso escasso. Limite espera e repetição e libere recursos no cancelamento. Quando houver empréstimo de capacidade ociosa, comprove que a reserva pode ser recuperada a tempo. Reutilize `rate-limiting-and-backpressure` para as políticas de admissão e fluxo.
3. Em ambiente de teste, reproduza carga simultânea nas jornadas. Compare checkout e exportações com o mesmo banco, por exemplo. Sature as exportações e verifique se o checkout preserva suas metas mesmo quando consultas de exportação ocupam CPU, I/O ou locks. Inclua dependência lenta, fila cheia, aumento de réplicas e recuperação do trabalho acumulado. Use `service-resilience-testing` para ensaios controlados de falha.
4. Registre por classe latência de cauda, sucesso, rejeição, espera e uso dos recursos. Verifique o teto global e o tempo de recuperação da fila. Antes de ampliar a mudança, defina como reverter o roteamento e drenar filas sem perder ou processar duas vezes o trabalho em andamento.

Entregue o mapa de contenção, os recursos isolados, os orçamentos por classe e global, os resultados dos testes e a estratégia de reversão.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para que um job de relatórios não derrube o checkout, reserve um pool de conexões e uma fila separados para cada carga, defina um teto de concorrência para o relatório, deixe-o rejeitar ou atrasar quando o limite acabar e prove em teste de carga que o checkout mantém a latência.
