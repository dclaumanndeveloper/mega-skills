---
name: transactional-outbox
description: "Use when reviewing or implementing reliable event publication with a transactional outbox, using a polling worker or change data capture with Kafka or RabbitMQ. Use também para revisar ou implementar a publicação confiável de eventos com outbox transacional, por worker de polling ou CDC com Kafka ou RabbitMQ."
---

# Publicação confiável com Transactional Outbox

Use a primeira parte para leitura e planejamento. Use a segunda quando o pedido incluir implementação e testes.

## Parte 1 — Leitura e planejamento

- Mapeie as operações que gravam dados e precisam emitir eventos. Identifique onde a gravação é confirmada sem uma garantia de publicação e onde retries podem criar eventos duplicados. Localize a fronteira transacional no banco e nos pontos de entrada existentes.
- Identifique motor, versão, broker, contratos de eventos, consumidores, volume, latência e ordem exigida por entidade. Compare um worker de leitura periódica com captura de alterações (CDC). Considere suporte, carga no banco, retenção de logs e recuperação.
- Defina identificador estável do evento, tipo, versão, chave da entidade, payload mínimo e destino. Documente ordem exigida, retenção da outbox, confirmação esperada do broker e idempotência dos consumidores. Entregue plano com riscos, critérios de sucesso e estratégia de transição.

Em **modo somente leitura**, entregue pontos de publicação e riscos de perda ou duplicidade no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar o projeto.

## Parte 2 — Implementação e testes

### Persistir o evento

- Grave a mudança de negócio e o evento da outbox na mesma transação local. Use o mecanismo transacional e as convenções do projeto. Confirme que rollback reverte ambos e que retries da mesma intenção preservam a identidade lógica do evento.
- Preserve identidade, versão e dados necessários para a publicação. Proteja dados sensíveis e verifique compatibilidade com [event-schema-evolution](../event-schema-evolution/SKILL.md). Se houver migração de um publicador antigo, planeje a transição para evitar lacunas e envios duplicados.

### Publicar por worker ou CDC

- **Worker:** busque registros pendentes em lotes limitados. Coordene a reserva concorrente, permita retomada após expiração da reserva e evite manter transações abertas durante chamadas ao broker. Marque como publicado só após a confirmação exigida. Em erro transitório, use retries limitados com espera progressiva. Para resultado incerto, preserve o ID ao tentar novamente.
- **CDC:** capture inserções da outbox usando [change-data-capture](../change-data-capture/SKILL.md). Defina o ponto inicial e se os registros existentes devem ser publicados. Avance o checkpoint apenas após confirmar a entrega correspondente ao destino. Se o conector não oferecer entrega direta ao broker escolhido, use uma ponte com checkpoint durável e confirmação. Exclua eventos de manutenção da outbox, como remoções por retenção, do fluxo de negócio.
- **Kafka:** publique com a chave de partição definida. Preserve a ordem por entidade quando exigida e use as garantias de confirmação do cliente de acordo com [kafka-stream-processing](../kafka-stream-processing/SKILL.md).
- **RabbitMQ:** use publisher confirms e trate publicações sem rota conforme [rabbitmq-implementation](../rabbitmq-implementation/SKILL.md). Uma confirmação do broker pode acompanhar uma mensagem sem destino. Verifique o roteamento antes de concluir a entrega.
- Trate a publicação como entrega pelo menos uma vez quando o fluxo puder repetir após falha. Garanta aplicação idempotente no consumidor conforme [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md). Observe backlog, idade do evento mais antigo, falhas e atraso de captura. Mantenha registros até o ponto de recuperação definido.

### Verificar e entregar

- Em ambiente autorizado, teste rollback, queda após commit e antes do envio, falha após confirmação e antes de marcar ou avançar o checkpoint, concorrência, ausência de rota e indisponibilidade do broker conforme o caminho. Confirme publicação eventual, unicidade dos efeitos, ordem necessária e retomada. Use dados de teste.
- Entregue migrations, código ou configuração, métricas, testes executados e procedimento de recuperação. Registre quais caminhos e brokers foram verificados e as pendências por ambiente.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Grave o pedido e o evento na mesma transação. Simule uma queda logo após o commit. Após reiniciar o worker ou conector, confirme que o pedido chega ao consumidor. Simule nova queda antes de registrar a confirmação local e verifique que uma eventual reentrega preserva o identificador e não duplica o efeito.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
