---
name: monorepo-build-and-ci
description: "Use when organizing JavaScript, TypeScript, or polyglot monorepos and improving build and CI performance. Use ao estruturar monorepos e implementar cache, grafo de dependências e execução seletiva no CI."
---

# Organização e otimização de monorepos

## Parte 1 — Leitura e planejamento

1. Leia a estrutura de aplicações e bibliotecas, os manifests, lockfiles, configurações de build e workflows do CI. Mapeie dependências diretas, transitivas e geradas, incluindo contratos e artefatos compartilhados entre linguagens.
2. Identifique ciclos, imports fora dos limites dos pacotes e comandos que dependem do ambiente local. Meça tempos de instalação, build e testes com cache frio e quente. Identifique o caminho crítico do CI.
3. Defina as fronteiras de pacotes, os comandos oficiais e as entradas e saídas de cada tarefa. Especifique quando mudanças em arquivos globais, ferramentas ou lockfiles precisam invalidar o cache ou ampliar os testes.
4. Entregue o mapa de dependências, as métricas de referência e um plano de adoção com critérios de aceite e reversão. Para pedidos de auditoria, encerre após o diagnóstico.

## Parte 2 — Implementação e testes

1. Em JavaScript e TypeScript, reutilize o gerenciador e o lockfile existentes. Configure os workspaces e declare dependências internas nos manifests. Alinhe referências de projetos TypeScript, geração de tipos e ordem de build quando a stack usar esses mecanismos.
2. Em monorepos com várias linguagens, preserve os builds nativos e explicite suas entradas, saídas e dependências entre ecossistemas. Modele a geração de clientes e contratos como tarefas que precedem os builds consumidores.
3. Encadeie tarefas pelo grafo e cacheie somente resultados reproduzíveis. Inclua nas chaves as fontes, configurações, dependências, versões de ferramentas e variáveis relevantes sem registrar segredos. Restrinja gravações em caches compartilhados conforme a confiança do workflow.
4. Para execução seletiva no CI, use uma base Git válida, inclua os dependentes transitivos e trate alterações globais, renomeações e exclusões. Quando a base ou o grafo for insuficiente, execute o conjunto completo de verificações correspondente.
5. Valide em checkout limpo e compare execução completa e seletiva em mudanças representativas. Teste alterações em bibliotecas compartilhadas, contratos gerados, lockfiles e configurações globais. Compare tempos com cache frio e quente e verifique se restaurar artefatos produz o mesmo resultado esperado.
6. Entregue os comandos de desenvolvimento e CI, o mapa de tarefas e os resultados medidos. Documente diagnóstico de cache e o caminho para executar todas as verificações.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Em um monorepo cujo CI roda tudo a cada commit, monte o grafo de dependências, execute só os pacotes afetados, use cache de build e compare o tempo e a cobertura com a execução completa.

## Skills relacionadas

- [project-review-router](../project-review-router/SKILL.md) para selecionar revisões por ecossistema.
- [automated-regression-testing](../automated-regression-testing/SKILL.md) para verificações de regressão no CI.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
