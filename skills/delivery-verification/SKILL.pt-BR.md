---
name: delivery-verification
description: "Use when verifying code changes, pull requests, deployments, or published artifacts before reporting completion. Use ao verificar entregas de código, PRs, deploys ou artefatos publicados."
---

# Verificação de entregas antes de concluir

## Parte 1 — Leitura e planejamento

1. Leia o pedido, os critérios de aceite e as instruções do projeto. Liste as entregas esperadas, o commit, PR, ambiente ou versão aplicável e o ponto de entrada que o usuário ou consumidor utiliza.
2. Associe cada requisito a uma verificação e ao resultado esperado. Reutilize testes, comandos, consultas e verificações existentes. Identifique as dependências de acesso, ambiente ou autorização antes de executar verificações com efeitos.
3. Para auditoria ou revisão, entregue a matriz com requisito, evidência disponível, resultado e lacunas. Mantenha as verificações sem alteração de código, deploy ou publicação quando o pedido for somente de revisão.

## Parte 2 — Execução e validação

1. Para código e PRs, confira o diff e os arquivos contra os critérios de aceite. Execute as verificações relevantes no estado final da mudança. Confirme que os checks remotos correspondem ao commit da entrega, incluindo etapas obrigatórias e resultados individuais de jobs quando necessário.
2. Para deploys, confirme o ambiente e a versão realmente ativa. Verifique o estado do deploy e exercite o ponto de entrada apropriado com uma checagem não destrutiva. Quando houver implantação gradual, registre a cobertura observada e o status da promoção.
3. Para artefatos publicados, confira destino, nome, versão e conteúdo. Verifique digest, assinatura ou instalação quando o requisito ou o formato exigir. Em entregas com vários destinos, registre os resultados separadamente.
4. Leia as saídas e associe cada resultado ao requisito. Se houver falha recuperável dentro do escopo autorizado, corrija e repita as verificações afetadas. Se uma checagem depender de acesso indisponível, registre o bloqueio e a evidência alternativa obtida.
5. Entregue os resultados por requisito, com comandos ou links, identidade do commit ou artefato e ambiente. Declare concluídos apenas os resultados sustentados pelas evidências e indique falhas e verificações pendentes.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Antes de dizer que um deploy terminou, confirme que a versão publicada é a esperada, rode a verificação de saúde e um fluxo principal e registre o que foi verificado e o que ficou sem verificar.

## Referência e skills relacionadas

- [Superpowers — Verification Before Completion](https://github.com/obra/superpowers/tree/main/skills/verification-before-completion) para exigir evidência antes de declarar conclusão. Esta skill acrescenta mapeamento por requisito e verificações em PRs, deploys e artefatos.
- [release-readiness-review](../release-readiness-review/SKILL.md) para avaliar prontidão antes da publicação.
- [release-versioning-and-publishing](../release-versioning-and-publishing/SKILL.md) para preparar e publicar releases.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
