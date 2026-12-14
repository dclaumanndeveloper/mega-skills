---
name: code-review-and-pr-feedback
description: "Use when reviewing a pull request or implementing and validating review feedback. Use ao revisar PRs ou aplicar e validar comentários de revisão."
---

# Revisão de código e resolução de comentários em PRs

## Parte 1 — Leitura e diagnóstico

1. Identifique a base, o commit atual, o objetivo do PR e os critérios de aceite. Leia o diff, arquivos relacionados, testes e verificações do CI. Examine os pontos de entrada e os contratos afetados.
2. Priorize regressões de comportamento, dados, compatibilidade e testes. Para cada achado, registre arquivo e linha, condição em que ocorre, consequência e critério de correção. Distinga evidência de hipótese e indique verificações pendentes.
3. Quando houver feedback, leia as conversas completas e confira se cada ponto ainda se aplica ao commit atual. Classifique em aplicável, já tratado, fora do escopo ou dependente de esclarecimento. Preserve o contexto de comentários feitos sobre versões anteriores.
4. Em pedidos de revisão, entregue os achados ordenados por impacto e o estado dos testes. Encerre após o relatório.

## Parte 2 — Implementação e validação

1. Implemente os pontos aplicáveis no menor escopo que resolva a causa e preserve os contratos existentes. Para feedback conflitante ou mudança de escopo, registre a decisão necessária e prossiga com os pontos independentes.
2. Execute as verificações relacionadas. Revise o diff final e confirme, para cada ajuste, qual trecho mudou e qual evidência demonstra o resultado. Registre limitações quando o CI ou o ambiente necessário estiver indisponível.
3. Prepare respostas curtas por comentário com a mudança, evidência ou justificativa. Publique respostas, resolva conversas ou envie commits ao PR somente conforme a autorização. Antes de resolver uma conversa, verifique se o comentário está tratado no commit relevante.
4. Entregue um resumo por ponto, com estado, arquivos, testes e pendências. Quando houver uma revisão posterior, confirme seu estado antes de declarar o PR aprovado ou pronto para merge.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Ao revisar um PR, leia a descrição e o diff, classifique cada comentário por severidade, aponte a evidência no código e, ao receber feedback, aplique cada pedido, rode os testes e responda com o resultado.

## Referência e skills relacionadas

- [OpenAI Skills — GH Address Comments](https://github.com/openai/skills/tree/main/skills/.curated/gh-address-comments) para identificar e responder ao feedback. Esta skill acrescenta revisão inicial e validação por comentário.
- [ci-failure-diagnosis-and-remediation](../ci-failure-diagnosis-and-remediation/SKILL.md) para falhas nas verificações do PR.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
