---
name: event-sourced-domain-state
description: "Use when domain write state must be reconstructed from an authoritative event stream (e.g. event sourcing, rebuild state from history, replay and evolve event schemas). Use ao projetar ou revisar Event Sourcing para o estado de domínio (p. ex.: event sourcing, reconstruir estado pelo histórico, reproduzir e evoluir eventos)."
---

# Event Sourcing para estado de domínio

## Parte 1 — Leitura e diagnóstico

1. Identifique quais operações precisam reconstruir o estado ou explicar a sequência de decisões. Confirme se o histórico será a fonte oficial do estado de escrita. Compare essa opção com um estado atual acompanhado de trilha de auditoria. Registre custo operacional, retenção, privacidade e limites de recuperação.
2. Defina a identidade dos agregados, os limites de consistência e a ordem dos fatos por fluxo. Modele comandos, eventos e transições inválidas. Especifique a versão inicial, a semântica de concorrência e as garantias de idempotência. Use `domain-driven-architecture` para esclarecer fronteiras de domínio.
3. Inventarie formatos históricos e dados que precisam ser protegidos. Documente como preservar a interpretação de eventos antigos e tratar correções e expiração de informações. Para adoção em sistema existente, defina o estado inicial verificável e a partir de quando o histórico é completo. Em modo somente leitura, entregue o diagnóstico e o plano.

## Parte 2 — Implementação e validação

1. Reconstrua o agregado com uma função determinística a partir dos eventos ordenados. Valide o comando contra esse estado. Grave os eventos resultantes de forma atômica com a versão esperada do fluxo. Em conflito, releia o estado e reavalie a regra antes de qualquer nova tentativa. Registre o identificador do comando e seu resultado junto com a gravação para reconhecer reentregas sem duplicar efeitos ou eventos. Rejeite a reutilização da chave para uma intenção diferente.
2. Mantenha a interpretação de formatos antigos com leitores compatíveis ou conversão determinística durante a leitura. Registre versão e sequência por fluxo. Em caso de evento desconhecido ou lacuna de sequência, interrompa a reconstituição e encaminhe o fluxo para diagnóstico. Se usar snapshots, valide que o estado a partir do snapshot e dos eventos seguintes coincide com a leitura integral.
3. Separe a aplicação de eventos ao estado da publicação e dos efeitos externos. Durante a reconstrução, mantenha efeitos desativados. Reutilize `event-schema-evolution` para contratos publicados e `read-models-and-projections` para as consultas derivadas. Quando precisar publicar com garantia de entrega, valide a fronteira de persistência e use `transactional-outbox` se adequado.
4. Teste comandos concorrentes que disputem a mesma invariante, o mesmo comando entregue duas vezes, conflito de versão e timeout depois da gravação. Reconstitua a partir de histórias antigas, com e sem snapshot, e compare o estado. Teste a recuperação sem chamadas externas e verifique que falhas de histórico ficam visíveis. Use `event-replay-and-dlq-recovery` para reprocessar mensagens em operação, quando aplicável.

Entregue os limites do agregado, o catálogo de eventos, o contrato de gravação, a estratégia de reconstrução e os resultados dos testes.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para uma conta com saldo, grave os eventos de depósito e saque como fonte de verdade, reconstrua o saldo a partir deles e teste a reprodução do histórico e a evolução do formato de um evento.
