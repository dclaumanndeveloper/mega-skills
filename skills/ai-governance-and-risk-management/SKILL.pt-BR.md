---
name: ai-governance-and-risk-management
description: "Use when classifying the risk of an AI system, documenting models and data, defining human oversight, or setting change-control and accountability rules for AI in production. Use para classificar o risco de sistemas de IA, documentar modelos e dados, definir supervisão humana e regras de mudança e responsabilidade em produção."
---

# Governança e gestão de risco de sistemas de IA

Esta skill trata das **decisões e da documentação** que cercam um sistema de IA. Os controles técnicos ficam em [llm-output-safety-guardrails](../llm-output-safety-guardrails/SKILL.md) e [ai-agent-action-approval](../ai-agent-action-approval/SKILL.md), a resposta a incidentes em [ai-incident-response](../ai-incident-response/SKILL.md) e as bases legais de dados pessoais em [privacy-rights-and-consent-management](../privacy-rights-and-consent-management/SKILL.md). Não oferece parecer jurídico: aponte onde a revisão jurídica é necessária.

## Parte 1 — Leitura e diagnóstico

1. Inventarie os sistemas de IA em uso ou previstos: finalidade, decisão que apoiam, quem é afetado, modelo e provedor, fontes de dados, nível de automação e responsável por cada um. Inclua IA embutida em ferramentas de terceiros e usos informais.
2. Classifique o risco de cada sistema por impacto e reversibilidade da decisão (acesso a crédito, emprego, saúde, educação e segurança pesam mais que recomendação de conteúdo), uso de dados pessoais ou sensíveis, autonomia e grupos vulneráveis. Registre o critério usado e qual regulação aplicável precisa de revisão jurídica.
3. Verifique a documentação existente: finalidade e limites de uso, dados de treino e avaliação, métricas por subgrupo, limitações conhecidas, versão e data de cada modelo e prompt. Compare com o que o sistema realmente faz em produção.
4. Avalie a supervisão humana: quem pode revisar, contestar ou desligar uma decisão, em quanto tempo, com que informação e com que autoridade. Confira se a revisão é real ou apenas formal.

Em **modo somente leitura**, entregue o inventário e os achados no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar o projeto.

## Parte 2 — Implementação e validação

1. Crie para cada sistema uma ficha de modelo e de sistema versionada: finalidade, usos proibidos, dados, avaliação, limites, riscos residuais, responsável e data da última revisão.
2. Defina, por nível de risco, os controles exigidos: avaliação antes do lançamento, revisão humana, registro de decisões, canal de contestação, monitoramento de qualidade e viés e critério de desligamento.
3. Exija revisão formal para mudar modelo, provedor, prompt de sistema, fonte de dados ou finalidade, usando [prompt-versioning-and-release](../prompt-versioning-and-release/SKILL.md) e [ai-provider-migration](../ai-provider-migration/SKILL.md) para o processo técnico.
4. Registre decisões e exceções com data e aprovador, e defina o que dispara uma reavaliação: incidente, queda de métrica, mudança regulatória ou novo público.
5. Valide com um caso real: escolha um sistema de risco alto, percorra o ciclo de classificação, documentação, revisão e desligamento e corrija as lacunas encontradas.

## Entrega

Entregue o inventário, a classificação com o critério, as fichas, os controles exigidos por nível, as pendências com responsável e as questões que exigem revisão jurídica.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para um assistente que pré-seleciona candidatos a vagas, classifique-o como risco alto, documente os dados e as métricas por grupo, exija revisão humana de toda recusa, ofereça canal de contestação e reavalie a cada troca de modelo.

## Skills relacionadas

- [llm-output-safety-guardrails](../llm-output-safety-guardrails/SKILL.md) para os controles técnicos de entrada e saída.
- [agent-evaluation-and-regression](../agent-evaluation-and-regression/SKILL.md) para avaliação contínua com conjuntos de teste.
- [ai-incident-response](../ai-incident-response/SKILL.md) para contenção e investigação quando algo falha.
- [privacy-impact-assessment-and-privacy-by-design](../privacy-impact-assessment-and-privacy-by-design/SKILL.md) para a avaliação de impacto à privacidade de sistemas de IA.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
