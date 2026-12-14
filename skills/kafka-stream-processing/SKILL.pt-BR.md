---
name: kafka-stream-processing
description: "Use when reviewing, planning, implementing, or testing conventional Kafka consumers or Kafka Streams topologies with windows and aggregations. Use também para revisar, planejar, implementar e testar consumidores Kafka convencionais ou topologias Kafka Streams com janelas e agregações."
---

# Kafka e processamento de eventos em tempo real

Use a primeira parte para revisar e planejar. Use a segunda quando o pedido incluir mudanças no projeto.

## Parte 1 — Leitura e planejamento

- Inspecione em leitura a configuração e o código. Identifique a versão do Kafka e dos clientes, tópicos, partições, chaves, grupos, retenção, compactação e contratos de eventos. Mapeie quais efeitos são gravados em Kafka e quais dependem de bancos ou APIs.
- Registre requisitos de ordem por chave, atraso aceitável, recuperação e reprocessamento. Meça lag por partição, idade dos eventos, distribuição de chaves e duração do processamento quando a telemetria estiver disponível. Avalie impacto de aumentar partições sobre a ordem por chave.
- Escolha consumidor convencional para efeitos simples ou Kafka Streams para transformações, joins e agregações com estado, conforme o projeto. Para janelas, defina tempo do evento, duração, atraso permitido e comportamento para registros tardios. Entregue plano, garantias, riscos, critérios de aceitação e lacunas.

Em **modo somente leitura**, entregue tópicos, produtores, consumidores e riscos de entrega no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar o projeto.

## Parte 2 — Implementação e testes

### Consumidores convencionais

- Configure produtores para as garantias de entrega do projeto. Use chave estável para manter eventos relacionados na mesma partição. Preserve identificadores em novas tentativas e verifique compatibilidade com [event-schema-evolution](../event-schema-evolution/SKILL.md).
- Confirme o próximo offset somente após persistir os efeitos até a última posição concluída sem lacunas na partição. Ao perder a atribuição durante um rebalanceamento, pare o trabalho daquela partição e trate efeitos já iniciados. Preserve deduplicação ou idempotência nos destinos externos. Use [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md) para resultados indeterminados.
- Controle concorrência, pausas de consumo e tentativas para respeitar a capacidade do destino. Verifique o impacto sobre a ordem antes de desviar mensagens para filas de retry ou de falhas. Configure recuperação com [event-replay-and-dlq-recovery](../event-replay-and-dlq-recovery/SKILL.md) quando aplicável.

### Kafka Streams

- Versione a topologia e preserve o identificador da aplicação em atualizações compatíveis. Defina serdes, particionamento, reparticionamento, stores e changelogs. Antes de mudar o estado, planeje a compatibilidade e, quando necessário, uma reconstrução em paralelo.
- Use timestamps dos eventos conforme o contrato, configure janela, período de tolerância e retenção do estado. Documente se o destino recebe resultados intermediários ou finais e como são tratados eventos após o fechamento da janela.
- Quando houver suporte e necessidade, use `exactly_once_v2` para o processamento entre tópicos Kafka e o estado mantido pelo Streams. Para efeitos em bancos ou APIs, implemente garantias próprias no destino.

### Verificar e entregar

- Em ambiente autorizado, teste publicação, consumo, reinício, rebalanceamento, duplicatas e falha entre o efeito e o commit do offset. Para Streams, teste limites da janela, eventos fora de ordem, atraso além da tolerância e restauração de estado. Use testes determinísticos da topologia e um broker de teste para verificar integração e recuperação.
- Entregue configuração, código, evidências de atraso e consistência, procedimento de retomada e verificações pendentes. Execute mudanças em tópicos, offsets ou aplicações compartilhadas conforme a autorização para aquele ambiente.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para atualizar um índice de pedidos, use a chave do pedido e rejeite atualizações mais antigas que a versão indexada. Para contar pedidos por minuto, use uma janela baseada no horário do evento, teste chegadas tardias e confirme que o estado é restaurado após reiniciar a aplicação.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
