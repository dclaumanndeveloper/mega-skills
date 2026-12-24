---
name: concurrency-and-race-condition-diagnosis
description: "Use when diagnosing or preventing race conditions, deadlocks, lost updates, and thread-safety bugs in application code, jobs, and database transactions. Use para diagnosticar e prevenir condições de corrida, deadlocks, atualizações perdidas e falhas de thread safety em código, jobs e transações de banco."
---

# Concorrência e condições de corrida

Esta skill trata de **defeitos causados pela ordem ou pela sobreposição de execuções**. O método geral de investigação fica em `../systematic-bug-diagnosis/SKILL.md`, efeitos duplicados por reentrega em `../idempotency-and-reconciliation/SKILL.md`, testes instáveis em `../flaky-test-diagnosis-and-remediation/SKILL.md` e lentidão de banco em `../database-performance-optimization/SKILL.md`.

Para distribuir cálculos intensivos em CPU entre workers locais, use [parallel-processing-and-worker-pools](../parallel-processing-and-worker-pools/SKILL.md).

## Parte 1 — Leitura e diagnóstico

1. Descreva o sintoma e quando ele aparece: resultado errado só sob carga, valor perdido, duplicidade, travamento, falha intermitente ou degradação com mais threads. Registre o runtime, o modelo de concorrência (threads, event loop, processos, workers, réplicas) e o banco ou cache envolvido.
2. Localize o **estado compartilhado**: variáveis globais e singletons, caches em memória, arquivos, linhas e contadores no banco, filas e recursos externos. Marque as operações do tipo ler-decidir-escrever que não são atômicas.
3. Classifique o padrão suspeito: condição de corrida (verificar e depois agir), atualização perdida, leitura suja ou não repetível, deadlock por ordem inconsistente de locks, inanição, vazamento de lock, publicação insegura de objeto e uso de estruturas não thread-safe.
4. Reproduza de forma determinística quando possível: aumente a concorrência, insira atrasos ou pontos de sincronização no teste, use detectores do runtime (por exemplo, race detectors, thread sanitizers ou logs de deadlock do banco) em ambiente de teste e registre as condições que não foi possível reproduzir.

Em **modo somente leitura**, entregue o inventário de estado compartilhado e os achados, no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar código.

## Parte 2 — Implementação e validação

1. Escreva primeiro um teste que falhe pelo motivo descrito, com concorrência forçada, e confirme que ele falha antes da correção.
2. Escolha o mecanismo pela natureza do problema, na menor escala que resolva: operação atômica (incremento ou atualização condicional no banco), restrição de unicidade, lock otimista com coluna de versão, `SELECT ... FOR UPDATE` ou lock consultivo para seções críticas, nível de isolamento adequado, fila serializada por chave ou estrutura imutável. Prefira eliminar o estado compartilhado a protegê-lo.
3. Evite deadlocks com ordem global de aquisição de locks, escopo mínimo, timeouts e detecção com repetição segura. Não segure locks durante chamadas de rede nem entre transações.
4. Confirme que a correção não criou contenção: meça latência e vazão antes e depois sob carga representativa, conforme `../load-and-capacity-testing/SKILL.md`.
5. Repita o teste de concorrência muitas vezes e com cargas diferentes, mantenha-o na suíte de regressão e registre causa, mecanismo escolhido, trade-offs e o que não pôde ser verificado.

## Entrega

Entregue o relatório (estado compartilhado, causa demonstrada), o teste de regressão, a correção, as medições antes e depois e os cenários ainda sem cobertura.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se dois pedidos simultâneos reduzem o mesmo estoque e o saldo fica errado, escreva um teste com requisições paralelas, troque a leitura seguida de escrita por uma atualização condicional atômica e confirme que o saldo final fica correto em centenas de repetições.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
