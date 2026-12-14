---
name: git-worktree-workflows
description: "Use when developing features and fixes in parallel or reviewing and testing pull requests in isolated Git worktrees. Use ao desenvolver em paralelo ou revisar PRs com Git worktree."
---

# Trabalho paralelo com Git worktree

## Parte 1 — Leitura e planejamento

1. Leia as instruções do repositório e confira o estado do checkout atual, as branches, as referências remotas e as worktrees registradas. Identifique alterações locais e branches já em uso. Preserve o trabalho existente.
2. Defina a revisão de base, o diretório e a finalidade da worktree. Para implementar, use uma branch própria a partir da base confirmada. Para revisão sem alterações, use o commit exato do PR em modo detached quando adequado.
3. Mapeie dependências, variáveis, portas, serviços locais e bancos que possam colidir. Identifique a configuração mínima e os testes iniciais. Para pedidos de planejamento, entregue a base, o diretório proposto e os recursos que exigem isolamento.

## Parte 2 — Implementação e validação

1. Crie a worktree em um caminho disponível respeitando as convenções do projeto. Confirme diretório, commit e branch antes de editar ou executar comandos. Em revisão de PR, verifique que a revisão corresponde ao commit apresentado.
2. Prepare as dependências com os comandos do projeto e use portas, bancos ou namespaces independentes quando houver concorrência. Execute a verificação inicial e registre falhas presentes na base.
3. Para funcionalidades e correções, trabalhe na branch isolada e valide o diff e a suíte pertinente. Para PRs, confira o diff contra a base e rode os testes relevantes. Se precisar alterar a revisão, use uma branch própria e preserve o commit de referência.
4. Ao concluir, informe o caminho, a branch ou o commit, e os resultados. Antes de remover uma worktree, confira arquivos modificados ou não rastreados, commits ainda não preservados e processos em execução. Use a remoção normal do Git quando autorizada e preserve a worktree se houver trabalho pendente.

## Entrega

Entregue os worktrees criados e removidos, o estado das branches, o resultado dos testes em cada um e qualquer trabalho não integrado que ainda exista.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para revisar um PR sem interromper o trabalho atual, crie um worktree separado para a branch do PR, rode os testes lá e remova o worktree ao terminar, sem tocar na branch de trabalho.

## Referência e skills relacionadas

- [Superpowers — Using Git Worktrees](https://github.com/obra/superpowers/tree/main/skills/using-git-worktrees) para seleção do diretório e verificação inicial. Esta skill acrescenta revisão por commit de PR e isolamento de serviços locais.
- [code-review-and-pr-feedback](../code-review-and-pr-feedback/SKILL.md) para revisão e tratamento de comentários.
- [reproducible-development-environments](../reproducible-development-environments/SKILL.md) para preparação do ambiente.
- [development-branch-integration](../development-branch-integration/SKILL.md) para integrar branches de desenvolvimento.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
