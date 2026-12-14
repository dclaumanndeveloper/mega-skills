---
name: react-nextjs-performance
description: "Use when auditing or improving React and Next.js performance, including App Router and Pages Router. Use ao medir e corrigir gargalos de desempenho em React e Next.js."
---

# Desempenho em React e Next.js

## Parte 1 — Leitura e diagnóstico

1. Identifique versões, rotas críticas, modelo de renderização e ferramentas de build. Em Next.js, determine se a rota usa App Router ou Pages Router. Leia as estratégias de busca de dados, cache e carregamento de componentes.
2. Meça uma referência com build de produção e condições registradas, incluindo rota, dados, dispositivo, rede e estado do cache. Use perfis do navegador, React Profiler, análise de bundle e telemetria disponível. Distinga medições de laboratório de dados de usuários.
3. Investigue requisições em cascata, volume de JavaScript por rota, custo de hidratação, renderizações repetidas e tarefas longas. Relacione cada achado à evidência e defina qual métrica deve melhorar, como LCP, latência de uma interação observada ou bytes transferidos.
4. Entregue a referência, os gargalos priorizados e os critérios de aceite. Para pedidos de auditoria, encerre após o diagnóstico.

## Parte 2 — Implementação e testes

1. Em React sem Next.js, elimine buscas redundantes ou sequenciais quando forem independentes, revise assinaturas e contextos que provoquem novas renderizações e adie código fora da jornada inicial. Aplique memoização a partir de um gargalo medido.
2. No App Router, revise limites entre componentes de servidor e cliente, streaming e estratégias de busca e revalidação suportadas pela versão. Mantenha dados personalizados fora de caches compartilhados e preserve a interação onde ela exige código no cliente.
3. No Pages Router, revise a escolha entre renderização no servidor, geração estática e busca no cliente conforme a necessidade de atualização e personalização. Meça o volume de propriedades serializadas, o JavaScript por página e as dependências carregadas globalmente.
4. Compare a versão anterior e a candidata nas mesmas condições, com repetições suficientes para observar variação. Verifique carregamento inicial e navegação, interações, erros, estados de carregamento e isolamento de dados quando mudar o cache.
5. Entregue as alterações, os resultados por rota, os comandos de reprodução e as condições não verificadas. Defina verificações de regressão quando a tarefa incluir integração ao CI.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se uma página do Next.js carrega lenta, meça o LCP e o tamanho do JavaScript, mova a busca de dados para o servidor, carregue sob demanda os componentes pesados e confirme a melhora nas métricas.

## Referência e skill relacionada

- [Vercel Agent Skills — React Best Practices](https://github.com/vercel-labs/agent-skills/tree/main/skills/react-best-practices) para padrões de renderização e busca de dados. Esta skill acrescenta diagnóstico por roteador e comparação reproduzível antes e depois.
- [frontend-performance-optimization](../frontend-performance-optimization/SKILL.md) para métricas e limites de desempenho no CI.
- [frontend-state-and-data-fetching](../frontend-state-and-data-fetching/SKILL.md) para cache de dados e estados de carregamento.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
