---
name: test-driven-development
description: "Use when developing a new feature or changing legacy code with a red-green-refactor cycle. Use ao desenvolver funcionalidades novas ou alterar código legado de forma guiada por testes."
---

# Desenvolvimento guiado por testes (TDD)

## Parte 1 — Leitura e planejamento

1. Leia os critérios de aceite, os pontos de entrada, os testes existentes e os comandos do runner. Traduza cada requisito em um resultado observável e escolha o menor nível de teste que exercite o contrato relevante.
2. Para funcionalidades novas, divida a entrega em comportamentos pequenos e verificáveis. Para código legado, identifique consumidores, dados anteriores e comportamentos a preservar. Quando faltar cobertura, planeje testes de caracterização para registrar o comportamento atual e confirme quais comportamentos devem mudar.
3. Execute a suíte relevante para estabelecer a referência. Registre falhas preexistentes ou dependências indisponíveis. Em pedidos de planejamento, entregue os casos prioritários e encerre nesta etapa.

## Parte 2 — Implementação e validação

1. **Vermelho.** Escreva um teste para o próximo comportamento pela interface normal. Execute-o e confirme que falha pelo motivo esperado. Corrija erros de configuração, descoberta ou dados de teste antes de interpretar a falha. Em código legado, confirme primeiro que os testes de caracterização passam para os comportamentos a preservar.
2. **Verde.** Faça a menor alteração que satisfaça o requisito e preserve os contratos existentes. Execute o novo teste e os relacionados. Repita o ciclo para valores de fronteira e caminhos de erro pertinentes.
3. **Refatoração.** Com os testes verdes, simplifique código e testes preservando as asserções de comportamento. Reexecute as verificações afetadas. Em código legado difícil de isolar, introduza um ponto de substituição pequeno e confirme que o fluxo original continua funcionando.
4. Valide o fluxo final e a suíte relevante. Entregue os testes, a implementação e os comandos e resultados que demonstram a falha inicial e a aprovação após a mudança. Declare as verificações que ficaram pendentes.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para uma regra de desconto, escreva um teste que falha, implemente o mínimo para passar, refatore com os testes verdes e repita para o próximo caso, começando pelos de borda.

## Referência e skills relacionadas

- [Superpowers — Test-Driven Development](https://github.com/obra/superpowers/tree/main/skills/test-driven-development) para o ciclo vermelho, verde e refatoração.
- [automated-regression-testing](../automated-regression-testing/SKILL.md) para estruturar a suíte de regressão.
- [incremental-legacy-modernization](../incremental-legacy-modernization/SKILL.md) para mudanças estruturais em etapas.
- [code-refactoring-and-safe-restructuring](../code-refactoring-and-safe-restructuring/SKILL.md) para reestruturar código existente em passos pequenos.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
