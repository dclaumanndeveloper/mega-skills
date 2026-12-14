---
name: frontend-state-and-data-fetching
description: "Use when designing or reviewing how a web frontend manages state and fetches data: server cache versus client state, loading and error states, mutations, forms, and consistency. Use para projetar ou revisar como o frontend web gerencia estado e busca dados: cache do servidor e estado do cliente, carregamento e erro, mutações, formulários e consistência."
---

# Estado e busca de dados no frontend

Esta skill trata do **estado da aplicação e do fluxo de dados com o servidor**. A API dos componentes fica em [react-component-composition](../react-component-composition/SKILL.md), o desempenho de carregamento em [react-nextjs-performance](../react-nextjs-performance/SKILL.md) e [frontend-performance-optimization](../frontend-performance-optimization/SKILL.md), o uso sem conexão em [offline-first-and-data-sync](../offline-first-and-data-sync/SKILL.md) e as atualizações do servidor em [realtime-updates-and-streaming](../realtime-updates-and-streaming/SKILL.md).

## Parte 1 — Leitura e diagnóstico

1. Classifique o estado existente em quatro tipos: dados do servidor (cache), estado de interface (modal aberto, aba), estado de formulário e estado de navegação (URL). Cada tipo tem dono e ferramenta próprios; misturá-los é a principal fonte de bugs.
2. Identifique duplicações da mesma informação em vários lugares, cópias de dados do servidor em estado global, `useEffect` que sincroniza estados entre si e requisições repetidas para o mesmo dado.
3. Revise os estados de cada busca: carregando, vazio, erro, dados antigos exibidos durante a atualização e falha parcial. Revise cancelamento de requisições obsoletas, corridas entre respostas fora de ordem e novas tentativas.
4. Revise mutações: atualização otimista com reversão em caso de erro, invalidação ou atualização dos dados relacionados, proteção contra envio duplo e mensagens de erro por campo.
5. Revise o que deve viver na URL (filtros, página, ordenação) para compartilhar e recarregar, e o que não pode ficar em armazenamento do navegador, como tokens e dados sensíveis.

Em **modo somente leitura**, entregue os achados no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar o projeto.

## Parte 2 — Implementação e validação

1. Use uma biblioteca de cache de dados do servidor da stack (por exemplo, TanStack Query, SWR ou o cache do framework) em vez de copiar respostas para um estado global. Mantenha estado global só para o que é realmente compartilhado no cliente.
2. Defina chaves de consulta estáveis, tempos de validade por tipo de dado, regras de invalidação após mutações e limites de nova tentativa só para falhas transitórias.
3. Padronize os estados de carregamento, vazio e erro com componentes reutilizáveis, e mostre dados antigos com indicação de atualização em vez de telas em branco.
4. Em formulários, valide no cliente para ajudar e no servidor para garantir, preserve o que o usuário digitou após erro, desabilite o envio durante a requisição e trate conflito de versão.
5. Teste carregamento, erro, vazio, resposta lenta e fora de ordem, mutação com falha e reversão otimista, navegação com filtros na URL e troca de conta com limpeza do cache.

## Entrega

Entregue o mapa de estado por tipo e dono, as alterações, os testes dos estados de borda e as decisões sobre cache, invalidação e armazenamento.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Em uma lista de tarefas com dados copiados para um estado global que ficam desatualizados, mova a lista para o cache de consultas, atualize otimistamente ao concluir uma tarefa com reversão em caso de erro, mantenha o filtro na URL e limpe o cache ao trocar de conta.

## Skills relacionadas

- [react-component-composition](../react-component-composition/SKILL.md) para a API dos componentes que consomem esse estado.
- [react-nextjs-performance](../react-nextjs-performance/SKILL.md) para busca de dados no servidor e carregamento.
- [offline-first-and-data-sync](../offline-first-and-data-sync/SKILL.md) para dados e edições sem conexão.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
