---
name: rabbitmq-implementation
description: Use when implementing RabbitMQ producers and consumers, configuring a broker, or improving the reliability and performance of an existing RabbitMQ integration. Use também para implementar ou otimizar produtores, consumidores, filas e confiabilidade no RabbitMQ.
---

# Implementação eficiente de RabbitMQ

Implemente ou otimize a integração com base no contrato de entrega e na carga real. Cubra execução local com Docker Compose e os requisitos de produção.

## 1. Mapear e definir a topologia

- Detecte linguagem, cliente AMQP, versão do RabbitMQ, método de implantação e topologia existente. Identifique produtores, consumidores, tamanho e volume de mensagens, latência, durabilidade e ordenação exigidas. Preserve contratos existentes ou prepare uma migração compatível.
- Defina exchanges, bindings, routing keys, filas, schemas versionados e identificadores estáveis. Use configurações compatíveis com a versão instalada. Considere quorum queues para filas duráveis que precisem de alta disponibilidade. Dimensione o cluster e valide o comportamento quando o quórum é perdido.
- Em Docker Compose local, configure versão da imagem, healthcheck, armazenamento e credenciais apropriados ao projeto. Em produção, configure TLS, identidades de aplicação, permissões por vhost, administração restrita, limites e monitoramento. Preserve dados ao atualizar a topologia. Para propriedades imutáveis, planeje nova fila e transferência controlada.

## 2. Implementar produtores e consumidores

- Reutilize conexões e gerencie canais conforme as regras do cliente. Use publisher confirms com limite de publicações em voo. Para publicações que precisam chegar a uma fila, use `mandatory` e correlacione os retornos com a publicação. Considere confirmação e roteamento antes de registrar sucesso.
- Quando a gravação no banco precisar gerar um evento, use outbox transacional ou mecanismo equivalente. Em timeout de confirmação ou perda da conexão, trate a entrega como indeterminada. Republicações usam o mesmo identificador e os consumidores toleram duplicatas.
- Use ACK manual após persistir o efeito e o registro de deduplicação na mesma transação quando estiverem no mesmo banco. Para efeitos externos, use uma chave de idempotência suportada pelo destino ou reconcilie o estado antes de repetir. Após reconexão, recupere canais, topologia e assinaturas conforme o cliente.
- Ajuste prefetch e concorrência conforme latência do handler, capacidade das dependências e necessidade de ordenação. Limite o buffer do produtor e respeite sinais de bloqueio do broker. Use retries limitados com espera para falhas transitórias. Direcione falhas permanentes ou tentativas esgotadas a uma DLQ e verifique a política de dead-letter e a durabilidade necessária antes de depender dessa entrega.

## 3. Medir e operar

- Registre uma linha de base de taxa de publicação e consumo, latência de confirmação e processamento, mensagens prontas e não confirmadas, reentregas, DLQ, conexões e alarmes de disco e memória. Ajuste prefetch, concorrência ou janela de publicação com carga representativa e verifique regressões.
- Teste publicação sem rota, timeout de confirmação, duplicata, queda após persistir o efeito e antes do ACK, consumidor lento e mensagem inválida. Em ambiente apropriado, verifique recuperação do broker e impacto da perda de um nó quando houver cluster.
- Entregue código, configuração e passos de execução. Documente garantias por etapa, métricas e alertas, procedimento de reprocessamento da DLQ e limites verificados. Inclua pendências de produção e instruções de reversão quando alterar uma integração existente.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Grave o pedido e a linha de outbox na mesma transação. O publicador aguarda o confirm e observa retornos de roteamento. Se o confirm expirar, mantenha o evento pendente e reutilize o identificador na nova tentativa. O consumidor registra o efeito e o identificador juntos antes do ACK. Uma reentrega após falha encontra o registro existente e confirma a mensagem, preservando o efeito já aplicado.

### Referências

- [Publisher confirms e ACKs](https://www.rabbitmq.com/docs/confirms)
- [Confiabilidade](https://www.rabbitmq.com/docs/reliability)
- [Quorum queues](https://www.rabbitmq.com/docs/quorum-queues)
