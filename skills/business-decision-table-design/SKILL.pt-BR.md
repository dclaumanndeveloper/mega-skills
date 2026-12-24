---
name: business-decision-table-design
description: "Use when business outcomes such as discounts, eligibility, or shipping depend on multiple conditions and need explicit precedence or effective dates. Use ao modelar e versionar tabelas de decisão de negócio."
---

# Tabelas de decisão para regras de negócio

## Parte 1 — Leitura e diagnóstico

1. Escolha uma decisão, identifique seu responsável e mapeie as regras atuais nos pontos de entrada que a utilizam. Liste entradas, unidades, origem dos dados, valores ausentes, resultados e exceções. Registre a referência de comportamento e se o resultado já foi comunicado ou gravado, como numa cotação emitida.
2. Modele cada regra com identificador, condições, resultado e vigência. Defina a política para múltiplas correspondências, como resultado único, precedência explícita ou composição de resultados. Defina o caso sem correspondência e diferencie ausência de dados de uma decisão válida que retorna um resultado vazio.
3. Revise lacunas, sobreposições, regras inalcançáveis e limites inclusivos ou exclusivos com o responsável. Defina o instante de avaliação, o fuso do negócio, a versão aplicável a operações em andamento e o tratamento de mudanças retroativas. Em modo somente leitura, entregue a tabela, os achados e o plano de validação.

## Parte 2 — Implementação e validação

1. Implemente a decisão piloto com o mecanismo adequado à complexidade e à stack, como tabela em código, configuração declarativa ou DMN. Mantenha a avaliação determinística a partir das entradas, do instante e da revisão escolhida. Aplique efeitos fora da avaliação. Selecione uma versão inteira por operação e mantenha identificáveis as revisões já publicadas.
2. Registre a revisão, os identificadores das regras aplicadas e o motivo do resultado, minimizando dados sensíveis. Para cotações e decisões já emitidas, preserve a revisão e o resultado conforme a política acordada. Se houver reavaliação autorizada, registre uma nova decisão vinculada à anterior.
3. Teste o ponto de entrada real com casos representativos, fronteiras de valores, dados ausentes, regras simultâneas e falta de correspondência. Teste imediatamente antes e no instante da mudança de vigência e confirme o comportamento de uma cotação emitida anteriormente. Compare uma revisão candidata com a referência usando entradas equivalentes sem disparar efeitos no caminho de comparação. Faça as divergências intencionais constarem nos critérios de aceite.
4. Ensaie ativação e reversão quando houver publicação independente. Verifique propagação e compatibilidade com `distributed-service-configuration`. Use `domain-state-machine-design` para as transições que consomem a decisão e `domain-driven-architecture` para esclarecer sua propriedade.

Entregue a tabela versionada, o contrato de avaliação, as regras de vigência e precedência e os resultados dos testes.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para regras de desconto que dependem de plano, volume e data, modele uma tabela com precedência e vigência, versione-a e teste os casos de sobreposição e de borda entre datas.

Para implementar um motor reutilizável com editor visual e execução de regras JSON, use [business-rules-engine-development](../business-rules-engine-development/SKILL.md). Em instalação parcial, use o contrato da tabela e registre as integrações pendentes.
