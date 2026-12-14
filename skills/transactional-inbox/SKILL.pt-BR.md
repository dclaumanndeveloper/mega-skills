---
name: transactional-inbox
description: "Use when reviewing, implementing, or testing reliable receipt and transactional deduplication of Kafka messages, RabbitMQ deliveries, or incoming webhooks. Use também para revisar, implementar e testar o recebimento confiável e a deduplicação transacional de mensagens Kafka, entregas RabbitMQ ou webhooks recebidos."
---

# Recebimento confiável com Transactional Inbox

Use a primeira parte para diagnosticar e planejar. Use a segunda quando o pedido incluir implementação.

## Parte 1 — Leitura e planejamento

- Mapeie em leitura produtores, consumidores, webhooks, pontos de confirmação e efeitos persistidos. Identifique a fronteira transacional e a falha entre entrega, gravação e confirmação. Defina se o contrato exige processamento síncrono ou permite confirmar a recepção durável e processar depois.
- Escolha uma identidade estável, com escopo de emissor, conta ou tenant e consumidor lógico conforme necessário. Confirme se o ID permanece igual em retries e replays. Registre como tratar IDs ausentes ou repetidos com conteúdo diferente. Use offset ou identificador de transporte somente quando sua estabilidade atender ao contrato.
- Dimensione retenção pela maior janela de retry, reprocessamento e recuperação esperada. Defina o procedimento quando o registro de deduplicação já tiver expirado. Documente ordenação, privacidade, volume, estados e critérios de aceitação.

## Parte 2 — Implementação e testes

- Garanta unicidade no armazenamento sob concorrência. Grave o marcador de processamento e as alterações locais de negócio na mesma transação. Em rollback, permita nova tentativa. Quando uma entrega repetir um efeito já confirmado, responda conforme o contrato sem reaplicá-lo. Se o mesmo ID identificar conteúdo materialmente diferente, registre o conflito e trate-o conforme a política.
- Para processamento assíncrono, confirme a entrada apenas após persistir uma recepção durável que possa ser retomada. Use estados e reservas recuperáveis. Grave a conclusão e o efeito local na mesma transação. Se o fluxo emitir eventos, use [transactional-outbox](../transactional-outbox/SKILL.md). Para efeitos externos, use [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md) e reconcilie resultados incertos antes de repetir.
- **Kafka:** confirme o próximo offset após persistir o processamento ou a recepção durável de todas as mensagens anteriores da partição. Trate rebalanceamento e evite avançar sobre trabalho pendente. Consulte [kafka-stream-processing](../kafka-stream-processing/SKILL.md).
- **RabbitMQ:** use ACK manual após o commit. Defina retries e encaminhamento de falhas conforme a política, preservando a identidade do evento. Consulte [rabbitmq-implementation](../rabbitmq-implementation/SKILL.md).
- **Webhooks:** valide assinatura, corpo original, janela e origem conforme o contrato do provedor antes de persistir. Na resposta síncrona, devolva sucesso após o efeito local persistir. Se o provedor aceitar processamento assíncrono, devolva sucesso após gravar a recepção durável. Proteja payloads e segredos.
- Em ambiente autorizado, teste duplicatas simultâneas, rollback, queda após commit e antes da confirmação, reprocessamento de eventos antigos, IDs conflitantes e retomada após falha. Confira contagem dos efeitos, offsets ou ACKs e resposta HTTP. Entregue código, configuração, evidências, métricas e procedimento de recuperação.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Ao receber um evento de pagamento, grave o ID do provedor e a atualização local do pedido na mesma transação. Se a resposta ou o ACK se perder, a próxima entrega encontra o registro concluído e retorna a confirmação apropriada sem atualizar o pedido novamente.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
