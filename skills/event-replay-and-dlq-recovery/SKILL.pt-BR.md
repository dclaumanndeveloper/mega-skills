---
name: event-replay-and-dlq-recovery
description: Use when diagnosing dead-letter queues, planning event replay, or implementing and executing authorized message recovery. Use também para diagnosticar DLQs, planejar replay de eventos e executar recuperação autorizada de mensagens.
---

# Reprocessamento de eventos e recuperação de filas

Recupere mensagens após verificar a causa da falha, a compatibilidade dos consumidores e o risco de efeitos duplicados. Use o mecanismo de recuperação da plataforma quando adequado.

**Modo de execução:** em pedidos de revisão ou auditoria, permaneça em modo somente leitura (sem editar arquivos, alterar CI, fazer deploy ou executar mudanças no ambiente) e entregue apenas diagnóstico e plano priorizado. Avance para modo implementação somente quando o pedido autorizar alterações explicitamente.

## 1. Diagnosticar e planejar

- Confirme ambiente, broker, fila, destino, período e responsáveis. Inspecione contagens, metadados e amostras por um mecanismo documentado. Em RabbitMQ, verifique se a inspeção altera o estado, a ordem ou as contagens de entrega antes de usá-la. Proteja payloads e dados pessoais.
- Agrupe por motivo, versão, idade e tipo de evento. Separe mensagens elegíveis, pendentes de investigação e destinadas à quarentena. Confirme que a causa foi corrigida e que o consumidor entende contratos antigos. Verifique expiração de regras de negócio, ordenação e dependências entre eventos.
- Defina recorte verificável, volume máximo, taxa, destino, janela, critérios de parada e quem pode autorizar. Simule o recorte e ensaie em ambiente isolado. Confirme a autorização antes de republicar mensagens reais ou avançar o cursor da recuperação.

## 2. Implementar e executar

- Preserve identidade original, correlação e atributos necessários. Registre tentativas de replay separadamente. Valide [idempotência e reconciliação](../idempotency-and-reconciliation/SKILL.md) e a janela de deduplicação para eventos antigos. Se ela tiver vencido, reconcilie efeitos já aplicados antes do replay.
- Em RabbitMQ, use confirmação de publicação e verifique roteamento conforme [rabbitmq-implementation](../rabbitmq-implementation/SKILL.md). Confirme a mensagem na origem após comprovar a entrega ao destino ou a transferência para armazenamento durável intermediário. Se houver falha entre republicar e confirmar a origem, espere duplicatas e deduplique. Reconcilie resultados indeterminados e registre checkpoints para retomada.
- Comece com um lote piloto. Confira o efeito no consumidor, não apenas a aceitação pelo broker. Respeite taxa, capacidade e ordenação. Pause se subirem os erros, o atraso ou a pressão na dependência. Encaminhe reincidências à quarentena conforme a política, evitando ciclos de replay.

## 3. Verificar e entregar

- Teste evento antigo, mensagens duplicadas, falha entre publicação e confirmação, roteamento inválido e retomada. Compare quantidades selecionadas, encaminhadas, concluídas, duplicadas, em aberto e em quarentena. Verifique a integridade dos efeitos finais.
- Entregue diagnóstico, plano, scripts ou configuração, evidências e pendências, reportando achados no esquema mínimo `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Registre o último checkpoint e distinga simulação, aceite pelo broker e processamento confirmado. Em instalações parciais, se alguma skill irmã referenciada não estiver instalada localmente, aplique a verificação mínima equivalente e registre o que ficou fora de escopo ou pendente em vez de falhar.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Após corrigir o consumidor de pedidos, selecione um lote piloto da DLQ e verifique se o schema antigo ainda é aceito. Republique com os identificadores originais, confirme que os pedidos foram processados e amplie em etapas enquanto o serviço permanecer dentro dos limites.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
