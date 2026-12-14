---
name: domain-state-machine-design
description: "Use when a business entity needs explicit lifecycle states, guarded transitions, or consistent handling of concurrent commands. Use ao modelar ou revisar máquinas de estados para fluxos de negócio."
---

# Máquinas de estados para fluxos de negócio

## Parte 1 — Leitura e diagnóstico

1. Escolha uma entidade e mapeie quem grava seu estado por todos os pontos de entrada, inclusive APIs, tarefas agendadas e eventos externos. Identifique estados implícitos, sinalizadores contraditórios e regras duplicadas. Separe estágios do ciclo de vida de atributos que podem variar de forma independente.
2. Faça uma tabela com estado de origem, comando ou evento, condições, ator, estado de destino e resultado observável. Inclua estados iniciais e terminais, prazos, transições proibidas e regras para comandos repetidos, eventos atrasados e concorrência. Registre as invariantes usando exemplos do negócio.
3. Inventarie estados persistidos e consumidores existentes. Defina como reconhecer dados legados e tratar estados sem correspondência. Em revisão somente leitura, entregue a tabela, os achados e o plano sem alterar código ou dados.

## Parte 2 — Implementação e validação

1. Concentre a decisão de transição no módulo responsável e faça os pontos de entrada existentes reutilizá-la. Aplique autorização e condições sobre o estado vigente. Persista a transição atomicamente, com transação ou escrita condicional conforme o armazenamento. Em conflito, releia e reavalie as condições. Preserve as respostas das quais os consumidores existentes dependem.
2. Distinga comando repetido, conflito concorrente e fato externo novo. Preserve identificadores necessários para deduplicação e não desfaça um estado terminal por evento atrasado. Por exemplo, uma confirmação de pagamento após cancelamento deve seguir a política de conciliação ou estorno e não reabrir automaticamente o pedido. Use `transactional-outbox` para efeitos que precisam ser publicados após o commit e `distributed-transactions-and-sagas` para compensações entre serviços.
3. Aplique o modelo a um fluxo piloto. Teste pelo ponto de entrada real transições válidas e inválidas, concorrência, reentrega, expiração, evento atrasado e leitura de registros antigos. Verifique que uma transição recusada não gera efeitos e que falhas de publicação não deixam a aplicação confundir intenção com efeito confirmado.
4. Registre a tabela e as evidências junto ao código. Use `domain-driven-architecture` para estabelecer propriedade entre módulos e `event-sourced-domain-state` quando o histórico de eventos for a fonte oficial do estado.

Entregue a tabela ou diagrama de estados, as invariantes, o fluxo piloto ou plano, os resultados dos testes e as pendências de compatibilidade.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para pedidos, liste os estados (criado, pago, enviado, entregue, cancelado), a tabela de transições com condição e ator, trate um segundo comando de pagar como idempotente, proíba cancelar um pedido entregue e proteja a transição contra dois comandos concorrentes com uma atualização condicional.
