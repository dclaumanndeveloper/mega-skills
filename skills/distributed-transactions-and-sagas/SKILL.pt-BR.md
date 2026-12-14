---
name: distributed-transactions-and-sagas
description: "Use when designing, reviewing, implementing, or testing sagas for multi-service business transactions and compensating actions (e.g. saga pattern, compensating actions, one step fails across services). Use também para desenhar, revisar, implementar ou testar sagas, transações distribuídas e ações de compensação (p. ex.: padrão saga, ações de compensação, falha em uma etapa entre serviços). Use for consistency across microservices without two-phase commit."
---

# Transações distribuídas e compensação

Coordene transações locais entre serviços com armazenamento próprio. Defina como cada etapa avança, se recupera ou compensa seus efeitos conforme os invariantes do negócio.

**Modo de execução:** em pedidos de revisão ou auditoria, permaneça em modo somente leitura (sem editar arquivos, alterar CI, fazer deploy ou executar mudanças no ambiente) e entregue apenas diagnóstico e plano priorizado. Avance para modo implementação somente quando o pedido autorizar alterações explicitamente.

## 1. Desenhar e revisar

- Mapeie o fluxo, donos do estado, limites transacionais, efeitos externos e condições de sucesso. Para cada etapa, documente entrada, saída, prazo, falhas recuperáveis, efeitos confirmados e compensações permitidas. Registre estados intermediários visíveis aos usuários.
- Reutilize a arquitetura do projeto. Em orquestração, persista o progresso e as decisões do coordenador. Em coreografia, documente quem emite e consome cada evento, as transições e como detectar uma saga que deixou de avançar. Versione contratos com [api-contract-compatibility](../api-contract-compatibility/SKILL.md).
- Identifique o ponto após o qual a reversão já depende de outra operação de negócio ou deixa de ser possível. Defina quando avançar até a conclusão, compensar ou encaminhar para reconciliação. Considere prazos, efeitos sobre terceiros e compensações que podem falhar.

## 2. Implementar e instrumentar

- Use identificadores estáveis para saga, etapas e compensações. Persista transições e proteja atualizações concorrentes com o mecanismo transacional do projeto. Use outbox quando uma transação local precisar publicar um evento compatível com sua gravação.
- Faça etapas e compensações idempotentes. Trate duplicatas, eventos fora de ordem, resultados atrasados e reinício do executor. Permita retries limitados para falhas transitórias. Em resultado indeterminado, consulte a fonte de verdade antes de repetir ou iniciar uma compensação que dependa desse resultado. Use [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md).
- Registre estado, transição, tentativa, horário e próximo passo com identificadores de correlação. Exponha métricas de sagas atrasadas, compensações pendentes e falhas terminais. Restrinja reprocessamentos manuais a ações autorizadas e registre quem as executou.

## 3. Testar e entregar

- Use ambiente autorizado com dados sintéticos e dependências isoladas. Teste sucesso, falha em cada etapa relevante, queda após gravar e antes de publicar ou confirmar, mensagens duplicadas ou fora de ordem, timeout com resultado incerto e falha na própria compensação.
- Confirme o estado final em todos os serviços, o número de efeitos persistidos e a capacidade de retomar ou reconciliar com segurança. Use [service-resilience-testing](../service-resilience-testing/SKILL.md) para falhas controladas e [automated-regression-testing](../automated-regression-testing/SKILL.md) para regressões.
- Entregue a revisão do desenho, estados e transições, alterações, matriz de falhas, resultados e procedimento para sagas pendentes, reportando riscos e achados no esquema mínimo `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Informe o que foi simulado, executado e o que ainda depende de validação. Em instalações parciais, se alguma skill irmã referenciada não estiver instalada localmente, aplique a verificação mínima equivalente e registre o que ficou fora de escopo ou pendente em vez de falhar.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se o checkout reservar estoque e confirmar o pagamento, mas a criação do envio expirar, confirme primeiro se o envio chegou a ser criado. Se a falha for recuperável, retome com a mesma identidade. Se o cancelamento for definitivo e permitido, coordene a liberação da reserva e o estorno conforme as regras do negócio. Preserve estado pendente se o estorno ficar indeterminado.

## Skills relacionadas

- [domain-state-machine-design](../domain-state-machine-design/SKILL.md) para modelar estados e transições do domínio.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
