---
name: development-branch-integration
description: "Use when finishing a development branch through a pull request or a local merge and validating the resulting state. Use ao integrar mudanças por PR ou entre branches locais e verificar a limpeza."
---

# Encerramento de branches e integração de mudanças

## Parte 1 — Leitura e planejamento

1. Leia as instruções do repositório e identifique a branch de origem, a de destino, os commits exatos e as worktrees associadas. Confira alterações locais, arquivos não rastreados e commits ainda sem referência remota.
2. Revise o diff contra a base comum e confirme se o conteúdo corresponde à entrega. Identifique testes obrigatórios, dependências entre branches, conflitos previsíveis e a estratégia de integração aceita pelo projeto.
3. Para PRs, confira proteções, aprovações e checks exigidos para o commit atual. Para integração local, confirme a branch de destino e avalie se ela divergiu desde a última verificação.
4. Registre o caminho de integração, as verificações e o que deve ser preservado antes da limpeza. Em pedidos de diagnóstico, encerre com o relatório.

## Parte 2 — Integração e validação

1. Respeite os hooks de git do repositório (como pre-commit e commit-msg) e a convenção de mensagens de commit; não os contorne com `--no-verify`, corrija a causa. Execute as verificações relevantes no estado que será integrado. Se a base mudar ou houver resolução de conflitos, revise as diferenças introduzidas e repita as verificações afetadas.
2. **Via pull request.** Prepare ou atualize o PR conforme solicitado, com base, escopo e evidências. Quando o merge estiver autorizado, confirme que os checks e aprovações correspondem ao commit atual e use a estratégia prevista. Confira o resultado na branch de destino.
3. **Integração local.** Use um checkout limpo ou uma worktree apropriada. Integre pela estratégia do projeto e preserve mudanças de terceiros ao resolver conflitos. Valide o diff resultante e os testes na branch de destino antes de publicar, quando a publicação estiver no escopo.
4. Antes de limpar branches ou worktrees, verifique alterações pendentes e confirme que a entrega pode ser recuperada na branch de destino ou por uma referência preservada. Em squash ou rebase, confira a equivalência das mudanças, pois os SHAs podem mudar. Remova apenas recursos autorizados e preserve os que ainda contêm trabalho pendente.
5. Entregue a referência do PR ou o commit resultante, os resultados dos testes, o estado da publicação e a situação das branches e worktrees.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Ao terminar uma feature, integre pelo PR depois de atualizar a branch com a base, rode os testes no resultado da integração e confirme que a branch e o worktree de trabalho foram limpos.

## Referência e skills relacionadas

- [Superpowers — Finishing a Development Branch](https://github.com/obra/superpowers/tree/main/skills/finishing-a-development-branch) para os caminhos de integração e encerramento.
- [git-worktree-workflows](../git-worktree-workflows/SKILL.md) para isolar e preparar checkouts.
- [delivery-verification](../delivery-verification/SKILL.md) para conferir evidências no estado final.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
