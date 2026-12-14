---
name: distributed-coordination-and-leader-election
description: "Use when designing or auditing distributed locks, leader election, leases and fencing tokens to prevent stale writes after failover. Use para projetar ou revisar coordenação distribuída, eleição de líder, locks distribuídos e bloqueio de escritas de líderes antigos."
---

# Coordenação distribuída e eleição de líder

## Parte 1 — Leitura e diagnóstico

1. Identifique o recurso protegido, as réplicas concorrentes e o efeito que exige exclusividade. Defina a unidade de liderança (global, cliente ou partição), o tempo aceitável sem líder e o comportamento seguro sem quórum.
2. Compare uma restrição transacional no próprio destino, uma fila particionada e uma concessão temporária (lease) em coordenador com consenso. Prefira o mecanismo mais simples que preserve a regra durante falhas.
3. Mapeie aquisição, renovação, liberação e todos os caminhos de escrita. Verifique pausas do processo, atrasos de rede e restauração do coordenador. A expiração do lease não interrompe um líder isolado nem cancela requisições em trânsito.

Em **modo somente leitura**, entregue o diagnóstico e os achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Encerre sem alterar sistemas ou injetar falhas.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

## Parte 2 — Implementação e validação

1. Use a primitiva documentada de eleição ou lock do coordenador. Atribua uma identidade por execução e uma geração estritamente crescente por aquisição bem-sucedida. Renove e libere condicionalmente pelo titular e geração. Dimensione a renovação com margem para os atrasos medidos.
2. Ao perder a confirmação dentro do prazo seguro, suspenda novos trabalhos e cancele os pendentes quando possível. Sem quórum, impeça novas eleições. Após recuperação, dispute a liderança novamente com espera aleatória limitada.
3. Antes de ativar o novo líder, registre sua geração no destino protegido. Em cada escrita, valide atomicamente o token de isolamento (fencing token) contra a geração ativa junto com a alteração. Impeça regressão após restauração. Se o destino não validar tokens, use uma barreira transacional confiável ou documente a garantia ausente.
4. Elimine efeitos repetidos da mesma geração por identificador da operação. Registre mudanças de liderança, falhas de renovação, tempo sem líder e escritas rejeitadas.
5. Em laboratório, pause o líder além da validade, eleja outro, confirme sua geração e retome o antigo. Verifique a rejeição de escritas atrasadas e da liberação pelo antigo titular. Simule partição, perda de quórum e reinício. Confirme retomada automática e ausência de efeitos conflitantes.

Entregue o diagrama de estados, a decisão de coordenação, alterações, histórico de operações e tempo de recuperação medido. Para reverter, suspenda escritores e preserve a geração máxima antes de reativar uma única versão compatível.

### Exemplo

Teste a eleição de líder com locks distribuídos em um agendador replicado. Após a geração 42 assumir a partição, retome a réplica da geração 41 e confirme que o destino rejeita escritas do líder antigo.

## Skills relacionadas

- [concurrency-and-race-condition-diagnosis](../concurrency-and-race-condition-diagnosis/SKILL.md) para corridas locais.
- [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md) para efeitos repetidos.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
