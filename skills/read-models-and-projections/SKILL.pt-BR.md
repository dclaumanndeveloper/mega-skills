---
name: read-models-and-projections
description: "Use when evaluating, implementing, or testing event-driven read models, materialized projections, and rebuilds (e.g. CQRS read model, denormalized view built from events, projection lagging or stale, rebuild a projection). Use também para avaliar, implementar ou testar modelos de leitura, projeções materializadas e reconstruções (p. ex.: modelo de leitura CQRS, visão materializada a partir de eventos, projeção atrasada, reconstruir projeção)."
---

# Modelos de leitura e projeções

Projete o modelo de leitura a partir de uma consulta real. Mantenha a fonte de verdade identificável e verifique o atraso, a consistência e a recuperação da projeção.

**Modo de execução:** em pedidos de revisão ou auditoria, permaneça em modo somente leitura (sem editar arquivos, alterar CI, fazer deploy ou executar mudanças no ambiente) e entregue apenas diagnóstico e plano priorizado. Avance para modo implementação somente quando o pedido autorizar alterações explicitamente.

## 1. Avaliar e desenhar

- Identifique consultas, consumidores, filtros, ordenação, permissões, volume e metas de latência e de atualização. Meça a referência. Documente quais dados precisam de consistência imediata e quais admitem atraso.
- Compare consultas diretas, views materializadas e projeções por eventos conforme a stack. Escolha a menor solução que atenda às metas e registre custos de armazenamento, atualização e operação.
- Defina fonte de verdade, schema, chaves, índices, versão, regras de acesso e transformação, inclusive remoções. Para eventos, confirme contrato, histórico disponível, particionamento, ordem e semântica de atualização.

## 2. Implementar a atualização

- Reutilize o pipeline existente. Preserve identidade estável de eventos e deduplique efeitos. Trate eventos atrasados com versão ou ordenação adequada à entidade. Quando houver lacunas que impeçam aplicar deltas, aguarde ou reconcilie com a fonte.
- Persista o avanço junto ao efeito quando possível. Confirme o evento após gravar a projeção e permita reentrega segura. Se a fonte oferecer posições independentes por partição, mantenha os checkpoints correspondentes e avance apenas pelo prefixo processado.
- Monitore idade dos dados, atraso, erros e divergências. Isole contas e aplique autorização nas leituras. Consulte [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md) e [event-replay-and-dlq-recovery](../event-replay-and-dlq-recovery/SKILL.md) conforme necessário.

## 3. Reconstruir e testar

- Construa a nova projeção em destino distinto. Vincule um snapshot consistente ao checkpoint correspondente ou reexecute o histórico disponível quando completo. Continue aplicando alterações até alcançar o ponto definido. Confirme a retenção necessária e impeça efeitos externos durante a reconstrução.
- Valide origem e projeção no mesmo ponto lógico com contagens, amostras, invariantes e consultas representativas. Teste inclusão e exclusão, duplicatas, atrasos, falha antes e depois do checkpoint, retomada e reconstrução com escritas concorrentes.
- Antes de trocar o destino de leitura, confirme compatibilidade, paridade, atraso aceitável e autorização. Preserve a projeção anterior durante a janela acordada. Planeje como mantê-la atualizada ou sincronizá-la antes de uma reversão.
- Entregue desenho, implementação, testes, métricas, limites e procedimentos de reconstrução e troca, reportando achados e divergências no esquema mínimo `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Registre quais etapas foram ensaiadas e quais ocorreram no ambiente de destino. Em instalações parciais, se alguma skill irmã referenciada não estiver instalada localmente, aplique a verificação mínima equivalente e registre o que ficou fora de escopo ou pendente em vez de falhar.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Uma visão de pedidos agrega pagamento, estoque e entrega. Teste reentregas e garanta que um status antigo não sobrescreva um novo. Reconstrua outra versão da visão, acompanhe as alterações durante o processo e compare com a fonte antes de trocar a consulta.

## Skills relacionadas

- [event-sourced-domain-state](../event-sourced-domain-state/SKILL.md) para derivar o estado do domínio a partir de eventos.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
