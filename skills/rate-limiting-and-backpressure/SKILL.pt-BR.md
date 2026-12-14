---
name: rate-limiting-and-backpressure
description: Use when designing, implementing, or testing HTTP rate limits, overload protection, and backpressure for queues and workers. Use também para auditar ou implementar rate limiting, proteção contra sobrecarga e backpressure em APIs e filas.
---

# Limites de tráfego e proteção contra sobrecarga

Controle a admissão de trabalho para manter os fluxos críticos dentro da capacidade medida. Preserve contratos, isolamento por cliente e integridade do processamento.

**Modo de execução:** em pedidos de revisão ou auditoria, permaneça em modo somente leitura (sem editar arquivos, alterar CI, fazer deploy ou executar mudanças no ambiente) e entregue apenas diagnóstico e plano priorizado. Avance para modo implementação somente quando o pedido autorizar alterações explicitamente.

## 1. Medir e definir políticas

- Identifique pontos de entrada, identidade autenticada, custo por operação, capacidade sustentada e limites das dependências. Use [load-and-capacity-testing](../load-and-capacity-testing/SKILL.md) e considere o tempo de reação do [escalonamento automático](../autoscaling-and-capacity-management/SKILL.md).
- Defina limites por cliente, operação e serviço quando pertinentes. Registre taxa, rajada, concorrência e comportamento quando atingir o limite. Reserve capacidade para fluxos críticos se o projeto exigir. Defina um teto de espera ou de fila para evitar crescimento sem limite.

## 2. Proteger APIs HTTP

- Reutilize o gateway ou middleware do projeto. Use uma identidade confiável e normalize chaves de contagem. Confirme quais limites são locais e quais precisam valer entre réplicas. Para limites compartilhados, verifique atomicidade, expiração e comportamento quando o armazenamento estiver indisponível.
- Emita 429 quando o solicitante exceder sua cota e 503 quando o serviço estiver temporariamente indisponível por sobrecarga geral, conforme o contrato. Use Retry-After quando houver uma estimativa apropriada. Limite retries com espera progressiva e jitter nos clientes controlados. Preserve idempotência para operações de escrita.

## 3. Controlar filas e workers

- Limite publicações em voo, buffers, prefetch e concorrência de consumo pela capacidade das dependências. Considere pools, réplicas em transição e tarefas que precisam de ordenação. Reutilize [rabbitmq-implementation](../rabbitmq-implementation/SKILL.md) quando aplicável.
- Defina o comportamento quando a fila ou dependência se aproximar do limite. Reduza a admissão, desacelere o produtor ou recuse trabalho conforme o contrato. Preserve garantias acordadas para tarefas já aceitas. Use retries limitados e evite reencaminhamento imediato em ciclo.
- Na redução ou interrupção de workers, drene tarefas e confirme a mensagem depois de persistir o resultado. Verifique reentrega e deduplicação quando o processamento for interrompido.

## 4. Testar e entregar

- Em ambiente autorizado, teste carga representativa, rajada de um cliente, múltiplas réplicas, recuperação do limitador, consumidor lento e saturação de dependências. Confirme que outros clientes mantêm os objetivos definidos e que o backlog volta a níveis normais.
- Meça latência por fluxo, rejeições por motivo, idade da fila, vazão concluída e carga na origem. Entregue política, configuração, testes, comparação antes e depois, condições de reversão e pendências, reportando achados no esquema mínimo `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Ative controles de produção dentro do escopo autorizado. Em instalações parciais, se alguma skill irmã referenciada não estiver instalada localmente, aplique a verificação mínima equivalente e registre o que ficou fora de escopo ou pendente em vez de falhar.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Aplique um limite por conta em uma API que cria pedidos e limite separadamente o trabalho simultâneo dos workers. Durante uma rajada de uma conta de teste, verifique 429 para essa conta, sucesso para as demais e estabilidade das conexões do banco.

## Skills relacionadas

- [business-flow-abuse-prevention](../business-flow-abuse-prevention/SKILL.md) para prevenir abuso de fluxos de negócio.
- [ddos-waf-and-bot-protection](../ddos-waf-and-bot-protection/SKILL.md) para a defesa na borda contra ataques e bots.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
