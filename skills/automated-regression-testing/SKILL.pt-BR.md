---
name: automated-regression-testing
description: Use when creating or extending automated test suites, preventing regressions, or configuring CI checks required for merging. Use também para criar ou ampliar testes automatizados, prevenir regressões e configurar checks obrigatórios no CI.
---

# Testes automatizados e regressão

## Detectar a stack

Inspecione manifestos, lockfiles, comandos, suítes e configuração de CI. Reutilize os frameworks do projeto. Se ainda não houver suíte, escolha ferramentas compatíveis com o runtime e comece pelos fluxos críticos. Em monorepos, inclua os dependentes de pacotes compartilhados na análise de impacto.

## Criar e verificar testes

- Planeje a estratégia pela pirâmide: muitos testes unitários rápidos para regras isoladas (um comportamento por teste, nomes que descrevem o cenário, sem depender de ordem ou de relógio real), menos testes de integração para fronteiras e poucos de ponta a ponta para as jornadas críticas. Para interfaces, use regressão visual com capturas comparadas a uma referência aprovada, fixando fontes, dados e animações e revisando cada diferença antes de atualizar a referência. Use o nível mais simples que cubra o comportamento. Use testes unitários para regras isoladas, integração para fronteiras como bancos e filas, e ponta a ponta para jornadas que precisam passar pelos pontos de entrada reais.
- Para regressões, registre a entrada e o comportamento esperado. Quando possível, confirme que o teste falha pelo motivo esperado na revisão com defeito e passa na revisão corrigida. Registre quando a revisão anterior estiver indisponível.
- Cubra os casos de sucesso, erro e limite pertinentes. Use dados de teste, dependências isoladas, relógio controlável e limpeza de estado. Preserve o isolamento em execução paralela.
- Rode os testes focados e as suítes afetadas. Para falhas intermitentes, preserve o primeiro resultado mesmo quando um retry passar e investigue ordem, concorrência e dependências. Se houver quarentena prevista pelo projeto, registre o responsável e o critério de retorno à suíte.

## Integrar ao CI e ao merge

- Use os comandos e versões reproduzíveis do projeto. Configure os eventos relevantes, como PR e fila de merge quando houver. Execute código de origem não confiável sem credenciais privilegiadas.
- Calcule o escopo dentro de um workflow presente em todos os eventos exigidos. Use uma verificação final com nome estável. Ela pode passar para trabalhos comprovadamente fora do escopo e deve falhar se um teste obrigatório falhar, for cancelado ou ficar ausente. Inclua consumidores de bibliotecas compartilhadas.
- Confirme o nome emitido no CI antes de vinculá-lo à proteção de branch ou ao ruleset. Quando autorizado, configure a regra e verifique se um teste com falha bloqueia o merge e se um resultado saudável satisfaz a regra.
- Se faltar runner ou acesso ao repositório, valide localmente a configuração e os comandos disponíveis. Registre a execução remota e a ativação da regra como pendentes quando não puder verificá-las.

## Entregar

Informe cenários cobertos, comandos, revisões e resultados por suíte. Registre falhas intermitentes, limitações e estado da proteção de merge.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se um PR altera uma biblioteca compartilhada, verifique a biblioteca e seus consumidores. Se um PR muda apenas documentação fora do escopo, o check final ainda é emitido e registra que nenhum teste era necessário.

## Skills relacionadas

- [test-driven-development](../test-driven-development/SKILL.md) para conduzir o desenvolvimento por testes.
- [qa-planning-and-exploratory-testing](../qa-planning-and-exploratory-testing/SKILL.md) para planejamento de QA, exploração manual e triagem de defeitos.
- [combinatorial-testing-and-coverage](../combinatorial-testing-and-coverage/SKILL.md) para selecionar combinações em matrizes grandes de configuração.
- [changed-code-test-coverage](../changed-code-test-coverage/SKILL.md) para medir a cobertura do código alterado no PR.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
