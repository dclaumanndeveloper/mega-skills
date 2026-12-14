---
name: domain-driven-architecture
description: "Use when a software system needs domain boundaries, bounded contexts, clear ownership of business rules, or a gradual modularization plan. Use ao definir limites de domínio ou reorganizar regras de negócio entre módulos."
---

# Arquitetura orientada a domínios

## Parte 1 — Leitura e diagnóstico

1. Percorra fluxos representativos com as pessoas que conhecem o negócio. Registre termos, decisões, regras, exceções e estados. Quando o mesmo termo tiver significados diferentes, documente cada significado no contexto em que é usado.
2. Mapeie o fluxo no código, nas tabelas, nos eventos e nas APIs existentes. Identifique quem escreve cada dado, quais consumidores leem diretamente e onde regras se repetem. Distinga duplicação de uma decisão de negócio de políticas diferentes que apenas se parecem. Em modo de revisão, entregue os achados e o mapa sem alterar código ou dados.
3. Proponha contextos delimitados e explicite suas relações, responsabilidades e contratos. Identifique as invariantes que precisam ser garantidas em uma transação e os fluxos que podem tolerar consistência eventual. Escolha limites de módulos com base no negócio e avalie separadamente a topologia de implantação.
4. Escolha um fluxo representativo e pequeno para validar os limites. Registre as alternativas, os contratos a preservar e os critérios de aceitação. Use `architecture-documentation-and-decisions` para consolidar a decisão e o mapa.

## Parte 2 — Implementação e validação

1. Defina a interface pública do contexto e os tipos trocados. Mantenha as invariantes no módulo proprietário e traduza os conceitos quando cruzarem limites. Se uma área legada ainda depender de uma tabela ou modelo compartilhado, inventarie os acessos e migre os consumidores gradualmente por uma interface compatível.
2. Implemente o fluxo escolhido usando os pontos de entrada existentes. Registre quem pode escrever cada estado durante a transição e evite escritas concorrentes por caminhos diferentes. Em um fluxo distribuído, documente como tratar falhas, repetição e compensação quando aplicáveis. Use `distributed-transactions-and-sagas` se o fluxo precisar coordenar transações independentes.
3. Valide as regras com exemplos de negócio, incluindo exceções, transições inválidas e, quando aplicável, repetição, concorrência e falhas parciais. Teste os contratos para consumidores existentes e novos. Verifique a direção das dependências e o acesso aos dados conforme a política definida com `architecture-tests-and-module-boundaries`. Para mudanças em produção, ensaie desativar a rota nova e confira a compatibilidade com dados já gravados. Use `incremental-legacy-modernization` para planejar as próximas etapas.
4. Compare o comportamento do fluxo com a referência sem duplicar escritas nem efeitos externos e registre limites validados, dependências remanescentes e decisões pendentes. Se a evidência invalidar um limite proposto, ajuste o mapa antes de ampliar a adoção.

Entregue o glossário por contexto, o mapa de contextos e dados, os contratos do fluxo implementado e os resultados dos testes.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Em uma loja em que "cliente" significa coisas diferentes em vendas e em suporte, separe os dois contextos, defina quem é dono de cada dado, comunique-os por um evento com contrato e extraia primeiro o contexto com menos dependências, mantendo o restante no monólito.

## Skills relacionadas

- [business-decision-table-design](../business-decision-table-design/SKILL.md) para modelar regras de decisão em tabelas.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
