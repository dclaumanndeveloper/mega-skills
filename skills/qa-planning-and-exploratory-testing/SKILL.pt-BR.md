---
name: qa-planning-and-exploratory-testing
description: "Use when planning risk-based software QA, running manual exploratory sessions, triaging defects, or retesting fixes. Use para planejar QA por risco, conduzir testes exploratórios manuais, triar defeitos e revalidar correções."
---

# Planejamento de QA e testes exploratórios

## Parte 1 — Leitura e planejamento

1. Identifique a mudança, os critérios de aceite, o build em avaliação e as jornadas afetadas. Mapeie perfis, plataformas, integrações, flags e estados dos dados. Registre expectativas ausentes ou ambíguas e confirme-as com o responsável.
2. Priorize as jornadas pelo impacto para o usuário e pela probabilidade de falha. Monte a matriz de cobertura com jornada, risco, critério de aceite, ambiente, dados de teste e resultado esperado. Inclua caminhos representativos de sucesso, erro, interrupção e retomada.
3. Prepare roteiros de exploração com duração, objetivo, escopo, preparação e perguntas a investigar. Identifique o que exige validação humana, aparelho, conta ou ambiente específico. Em revisão somente leitura, entregue o plano e as lacunas sem alterar o projeto ou os dados de teste.

## Parte 2 — Execução, triagem e revalidação

1. Execute sessões autorizadas com contas de teste e dados sintéticos. Registre build, ambiente, flags relevantes e observações. Marque cada verificação como aprovada, reprovada, bloqueada ou não executada. Guarde evidências sanitizadas e diferencie observações inesperadas de defeitos confirmados.
2. Registre para cada defeito as precondições, os passos mínimos de reprodução, o resultado esperado e observado, a frequência e o impacto. Vincule relatos relacionados e verifique duplicatas. Classifique a severidade pelo impacto e alinhe a prioridade com o responsável.
3. Revalide no build que contém a correção. Repita o cenário original e confira as jornadas vizinhas. Registre a evidência antes de encerrar ou reabrir o defeito. Encaminhe casos estáveis e repetíveis para [automated-regression-testing](../automated-regression-testing/SKILL.md).
4. Entregue o plano de QA, a matriz de cobertura, as evidências das sessões, os defeitos priorizados, as revalidações e os riscos residuais. Envie as evidências e os bloqueios pendentes para [release-readiness-review](../release-readiness-review/SKILL.md).

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Ao alterar o checkout, explore interrupção de pagamento, retorno ao carrinho e nova tentativa após recusa com dados de teste. Se o carrinho perder o estado, registre o build e os passos de reprodução e confirme a correção no build atualizado.

[user-acceptance-testing](../user-acceptance-testing/SKILL.md) para homologação com representantes e aceite do negócio.

Em instalação parcial, use as verificações equivalentes do projeto e registre as pendências.
