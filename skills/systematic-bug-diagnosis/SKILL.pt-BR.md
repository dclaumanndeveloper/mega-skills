---
name: systematic-bug-diagnosis
description: "Use when diagnosing application bugs and validating fixes with regression tests. Use ao investigar bugs de aplicação, documentar a causa e validar correções."
---

# Diagnóstico sistemático de bugs

## Parte 1 — Leitura e diagnóstico

1. Identifique o comportamento esperado, o observado, o impacto, o ambiente e a versão. Leia os contratos, o código e os testes do caminho afetado. Colete evidências sem expor dados pessoais ou segredos.
2. Reproduza pelo ponto de entrada normal com dados representativos em ambiente de teste. Registre comando, entradas, estado inicial e resultado. Se a falha for intermitente ou faltar acesso, documente as condições verificadas e o que falta para confirmar a causa.
3. Acompanhe o estado e os dados entre componentes até localizar o primeiro desvio. Compare com um caso bem-sucedido. Quando houver uma faixa confiável de revisões, considere uma busca binária em checkout isolado.
4. Formule uma hipótese por vez e escolha uma verificação cujo resultado possa confirmá-la ou descartá-la. Entregue um relatório com reprodução, comportamento esperado e observado, evidências, causa confirmada ou hipótese, impacto e correção proposta. Para pedidos de diagnóstico, encerre após o relatório.

## Parte 2 — Implementação e testes

1. Crie um teste de regressão pelo ponto de entrada que manifesta o problema. Confirme que ele falha antes da correção pelo motivo descrito. Quando a falha exigir infraestrutura indisponível, use a evidência reproduzível mais próxima e declare a limitação.
2. Corrija a causa no componente responsável com a menor mudança que preserve os contratos existentes. Quando houver efeitos persistentes ou resultados parciais, trate a consistência e a possibilidade de reprocessamento no escopo autorizado.
3. Execute o teste de regressão, os testes relacionados e o fluxo original de reprodução quando possível. Compare os resultados. Se o problema continuar, retome a investigação a partir da evidência nova.
4. Entregue a correção, a causa demonstrada, os comandos e os resultados antes e depois. Identifique o que permaneceu sem verificação.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se um pedido é cobrado duas vezes, reproduza com dados de teste, siga o fluxo até o primeiro ponto errado, escreva um teste que falha pelo motivo certo, corrija a causa e confirme que o teste passa.

## Referência e skills relacionadas

- [Superpowers — Systematic Debugging](https://github.com/obra/superpowers/tree/main/skills/systematic-debugging) para investigação por evidências e hipóteses. Esta skill acrescenta um relatório de diagnóstico e validação pelos pontos de entrada do projeto.
- [automated-regression-testing](../automated-regression-testing/SKILL.md) para organizar os testes de regressão.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
