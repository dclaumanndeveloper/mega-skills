---
name: combinatorial-testing-and-coverage
description: "Use when configuration combinations make exhaustive testing impractical and you need pairwise or higher-order interaction coverage. Use para reduzir matrizes de teste com cobertura combinatória por pares ou por grupos de fatores."
---

# Testes combinatórios e cobertura

## Parte 1 — Leitura e planejamento

1. Defina o comportamento a verificar e inventarie fatores como navegador, idioma, plano, forma de pagamento e flag. Liste os valores suportados e documente a origem de cada restrição. Se o produto suporta uma combinação cara ou indisponível no CI, registre uma lacuna de cobertura.
2. Comece pela cobertura por pares das interações válidas. Exija combinações de ordem superior ou cenários obrigatórios quando defeitos anteriores, regras de negócio ou riscos justificarem. Explicite casos de fronteira e rejeições esperadas.
3. Determine os resultados esperados a partir dos requisitos ou de uma referência independente. Em revisão somente leitura, entregue o modelo de fatores, as restrições, os cenários obrigatórios e a cobertura planejada.

## Parte 2 — Implementação e validação

1. Versione o modelo e gere uma matriz reproduzível com versão fixa do gerador e semente quando aplicável. Inclua linhas obrigatórias e identificadores estáveis. Reutilize os pontos de entrada de [automated-regression-testing](../automated-regression-testing/SKILL.md).
2. Verifique de forma independente se cada linha satisfaz as restrições e se todas as interações exigidas aparecem. Conte apenas combinações que possam integrar uma configuração completa válida. Confira se todos os valores suportados são atingíveis. Informe combinações descobertas e exclusões aprovadas.
3. Execute a matriz no CI e registre os casos executados, aprovados, reprovados e ignorados por identificador. Compare a cobertura planejada com a executada. Preserve os resultados de falha e trate casos ignorados ou bloqueados como não executados. Divida execuções caras entre PR e tarefas agendadas com requisitos de cobertura explícitos por etapa.
4. Valide o gerador e o relatório com um modelo pequeno de combinações válidas conhecidas. Inclua um novo valor e confirme que a matriz anterior é sinalizada como incompleta. Use [property-based-testing](../property-based-testing/SKILL.md) para verificar invariantes com entradas geradas.
5. Entregue o modelo, a matriz, os cenários obrigatórios, as evidências do CI e as lacunas de cobertura.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

No checkout, cubra pares válidos de plataforma, forma de pagamento e estado do cupom. Inclua um caso explícito de iOS com pagamento parcelado e cupom ativo quando essa interação entre três fatores tiver risco conhecido.

Em instalação parcial, use ferramentas equivalentes do projeto e registre as verificações pendentes.
