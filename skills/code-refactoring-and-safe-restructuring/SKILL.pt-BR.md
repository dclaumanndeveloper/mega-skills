---
name: code-refactoring-and-safe-restructuring
description: "Use when restructuring existing code without changing its behavior: small reversible steps under a test safety net, characterization tests for untested code, extract, rename and move operations, automated codemods, and keeping refactoring separate from feature changes (e.g. this function is too long to touch, rename across the codebase, split a big class, clean up before adding a feature). Use para reestruturar código existente sem mudar o comportamento: passos pequenos e reversíveis sob uma rede de testes, testes de caracterização para código sem testes, extrair, renomear e mover, codemods automatizados e a separação entre refatoração e mudança de funcionalidade (p. ex.: função longa demais para mexer, renomear em todo o código, dividir uma classe grande, limpar antes de acrescentar uma funcionalidade)."
---

# Refatoração e reestruturação segura de código

Para automatizar a detecção recorrente de violações com regras próprias de lint, use [custom-linter-and-static-analysis](../custom-linter-and-static-analysis/SKILL.md).

## Parte 1 — Leitura e planejamento

1. Defina o objetivo da refatoração em termos observáveis: reduzir o custo de uma mudança próxima, remover duplicação, separar responsabilidades, preparar um ponto de extensão. Registre o que não deve mudar (comportamento, API pública, desempenho, formato de dados) e o escopo permitido.
2. Leia o código alvo, seus chamadores e dependentes, a cobertura de testes existente e o histórico recente de mudanças e defeitos. Identifique os cheiros que justificam a mudança (função longa, classe com muitas responsabilidades, acoplamento, condicionais repetidas) e quais deles realmente atrapalham a tarefa em andamento.
3. Avalie a rede de segurança: os testes cobrem o comportamento que será tocado? Onde não cobrem, planeje testes de caracterização, que registram o comportamento atual, inclusive os defeitos, antes de mexer. Identifique áreas sem teste viável e o risco de tocá-las.
4. Divida o trabalho em passos pequenos e independentes, cada um com o resultado esperado e um ponto de volta. Decida o que pode ser automatizado por ferramentas de refatoração ou por codemods baseados em AST, e o que exige edição manual.
5. Entregue o plano com o objetivo, os passos na ordem, os testes necessários e os critérios de aceite. Em pedidos de análise, encerre com o relatório.

## Parte 2 — Execução e validação

1. Escreva primeiro os testes de caracterização para o que não tem cobertura, em torno das fronteiras que serão tocadas. Confirme que eles passam no código atual e falham quando o comportamento é alterado de propósito.
2. Aplique um passo por vez, mantendo os testes verdes entre os passos: extrair função ou classe, renomear, mover, inlinar, substituir condicional por polimorfismo, introduzir um parâmetro ou uma interface. Prefira as operações automáticas da IDE ou de uma ferramenta de AST a edições manuais em massa, e revise o diff gerado.
3. Para mudanças em muitos arquivos, use um codemod determinístico com exemplos de entrada e saída, execute-o primeiro em uma amostra e depois no restante e mantenha-o no histórico da mudança. Em APIs públicas, preserve a assinatura antiga como camada de compatibilidade até migrar os chamadores, e use [api-contract-compatibility](../api-contract-compatibility/SKILL.md) para conferir.
4. Separe a refatoração da mudança de comportamento: faça commits distintos, ou PRs distintos, para que cada um seja revisável. Se uma correção de defeito ou funcionalidade aparecer no caminho, registre-a e faça-a depois, com seus próprios testes.
5. Execute a suíte completa, os verificadores de tipos e de estilo e, quando houver risco de desempenho ou de contrato, benchmarks ou testes de compatibilidade. Para mudanças de alto risco, compare entradas e saídas antes e depois com [differential-testing-and-migration-validation](../differential-testing-and-migration-validation/SKILL.md).
6. Entregue o código reestruturado, os testes adicionados, o resumo dos passos e dos commits, as evidências de que o comportamento não mudou e o que ficou de fora, com o motivo.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Antes de acrescentar uma regra a uma função de 300 linhas, escreva testes de caracterização para as entradas principais, extraia o cálculo em funções menores uma de cada vez, rodando os testes a cada passo, publique isso num commit separado e só então implemente a regra nova em outro.

## Skills relacionadas

- [test-driven-development](../test-driven-development/SKILL.md) para o ciclo de testes que sustenta a refatoração.
- [technical-debt-assessment-and-prioritization](../technical-debt-assessment-and-prioritization/SKILL.md) para decidir o que vale refatorar.
- [differential-testing-and-migration-validation](../differential-testing-and-migration-validation/SKILL.md) para comparar o comportamento antes e depois.
- [incremental-legacy-modernization](../incremental-legacy-modernization/SKILL.md) para reestruturar sistemas inteiros em etapas.
- [code-review-and-pr-feedback](../code-review-and-pr-feedback/SKILL.md) para revisar a mudança.
- [typescript-strict-typing](../typescript-strict-typing/SKILL.md) para endurecer tipos e configurações do compilador em código TypeScript.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
