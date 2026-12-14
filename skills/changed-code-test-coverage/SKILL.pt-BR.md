---
name: changed-code-test-coverage
description: "Use when measuring test coverage for executable lines and branches changed in a pull request, annotating gaps, or enforcing a diff coverage policy in CI. Use para medir cobertura de linhas e ramificações alteradas, apontar lacunas no PR e validar critérios de cobertura no CI."
---

# Cobertura de testes no código alterado

## Parte 1 — Leitura e planejamento

1. Identifique a base do PR, o ancestral comum e a revisão testada. Inventarie formatos de cobertura, suítes, mapas de origem e a política para código gerado ou excluído. Confirme que os relatórios correspondem à revisão do código comparado.
2. Cruze linhas executáveis alteradas e ramificações associáveis com os relatórios. Distinga código coberto, descoberto, não executável, excluído e sem instrumentação. Considere renomes, exclusões e caminhos de monorepo. Informe cobertura de ramificações quando o formato permitir rastreá-las.
3. Priorize lacunas em fluxos críticos, como pagamentos e recuperação. Combine limites e responsáveis por exceções. Em revisão somente leitura, entregue achados, limitações da medição e verificações propostas.

## Parte 2 — Implementação e validação

1. Reutilize as ferramentas e os pontos de entrada de testes do repositório. Colete os relatórios das suítes ou partições exigidas na mesma revisão. Normalize caminhos e consolide os relatórios pelo mecanismo da ferramenta antes de cruzar posições executáveis com o diff do PR.
2. Publique as contagens de código coberto e descoberto e sinalize lacunas acionáveis no PR. Identifique relatórios ausentes ou desatualizados e trate-os conforme a política do CI. Quando não houver mudanças executáveis aplicáveis, marque a verificação como não aplicável.
3. Configure o CI para aplicar os limites acordados e os requisitos de ramificações críticas. Use [automated-regression-testing](../automated-regression-testing/SKILL.md) para cobrir comportamentos descobertos. Use [mutation-testing-and-assertion-quality](../mutation-testing-and-assertion-quality/SKILL.md) para avaliar se as asserções detectam comportamento incorreto.
4. Valide com exemplos de diffs e relatórios ou com um PR de teste. Cubra linha alterada sem execução, ramificação não exercitada, arquivo renomeado, dados ausentes e mudança só de documentação. Confirme que a falha esperada desaparece após a execução do teste relevante.
5. Entregue o relatório, a configuração, as evidências, as exceções aceitas e as lacunas de medição.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se um PR acrescenta uma ramificação de recusa de reembolso, confirme que o relatório aponta a lacuna até que um teste execute essa ramificação, mesmo com cobertura global alta.

Em instalação parcial, use as verificações equivalentes do repositório e registre as lacunas.
