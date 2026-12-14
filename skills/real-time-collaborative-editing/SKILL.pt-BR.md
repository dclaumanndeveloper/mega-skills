---
name: real-time-collaborative-editing
description: "Use when designing or reviewing multi-user simultaneous editing of shared documents or state, including conflict resolution (CRDT or operational transformation), presence, and undo. Use ao projetar ou revisar a edição simultânea por vários usuários de documentos ou estado compartilhado: resolução de conflitos (CRDT ou OT), presença e desfazer."
---

# Edição colaborativa em tempo real

Esta skill trata da **semântica da edição simultânea**. O transporte por WebSocket ou SSE fica em [realtime-updates-and-streaming](../realtime-updates-and-streaming/SKILL.md) e a edição de um único usuário sem conexão em [offline-first-and-data-sync](../offline-first-and-data-sync/SKILL.md). Para campos simples de um registro, uma versão esperada com rejeição de conflito basta e esta skill não é necessária.

## Parte 1 — Leitura e planejamento

1. Identifique o que será editado em conjunto: texto, lista ordenada, árvore, quadro, planilha ou campos de formulário. Defina o número de editores simultâneos, o tamanho dos documentos, o suporte offline e quais conflitos importam, como duas pessoas reescrevendo o mesmo parágrafo.
2. Escolha o modelo de convergência pelo tipo de dado: CRDT, que converge sem servidor central e serve bem a edição offline, ou transformação operacional, com um servidor que ordena as operações. Avalie bibliotecas maduras antes de implementar o algoritmo e registre a escolha com os custos de memória, de histórico e de migração.
3. Defina o que a aplicação promete: intenção preservada ou última escrita vence, comportamento de exclusões concorrentes, limites de tamanho do histórico e permissões por trecho. Mapeie autenticação e revogação de acesso durante a sessão.
4. Entregue o modelo de dados, a estratégia de convergência, o protocolo de sincronização e os critérios de aceite.

## Parte 2 — Implementação e testes

1. Persista o estado e o histórico necessário, compacte-o por política e versione o formato para permitir migração sem perder edições pendentes.
2. Implemente a presença (cursores, seleção, quem está online) como dado efêmero fora do documento, com tempo de expiração e sem armazenar dados pessoais além do necessário.
3. Defina o desfazer por usuário, de modo que desfazer não remova edições de outras pessoas, e o restaurar de versões anteriores.
4. Valide autorização no servidor para cada operação e limite a taxa e o tamanho para impedir abuso. Trate reconexão, retomada a partir do último estado confirmado e clientes que ficaram muito tempo desconectados.
5. Teste a convergência com muitos editores simulados, ordem e atrasos aleatórios, partições de rede, edições offline que voltam depois e exclusões concorrentes. Afirme que todas as réplicas terminam com o mesmo estado.

## Entrega

Entregue o modelo escolhido com justificativa, as alterações, os testes de convergência com sementes reproduzíveis, os limites medidos de tamanho e de usuários e o procedimento de recuperação de um documento corrompido.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para um editor de notas compartilhado, use uma biblioteca CRDT para o texto, mantenha cursores como presença efêmera, faça o desfazer valer só para as edições da própria pessoa e teste com cinco clientes simulados editando o mesmo parágrafo com rede instável.

## Skills relacionadas

- [realtime-updates-and-streaming](../realtime-updates-and-streaming/SKILL.md) para o canal de transporte e a retomada de conexões.
- [offline-first-and-data-sync](../offline-first-and-data-sync/SKILL.md) para edição offline de um único usuário.
- [authorization-and-tenant-isolation](../authorization-and-tenant-isolation/SKILL.md) para permissões por documento e por trecho.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
