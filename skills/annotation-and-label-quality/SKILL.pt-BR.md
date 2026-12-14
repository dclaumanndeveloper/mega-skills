---
name: annotation-and-label-quality
description: "Use when creating, auditing, or improving labeled datasets for machine learning, including annotation guidelines, annotator agreement, quality sampling, and label noise. Use para criar, auditar e melhorar conjuntos de dados rotulados para machine learning: guias de anotação, concordância entre anotadores, amostragem de qualidade e ruído de rótulos."
---

# Anotação e qualidade de rótulos

Esta skill trata da **produção e da qualidade dos rótulos**. O treinamento e a avaliação ficam em `../machine-learning-development/SKILL.md`, o corte temporal de rótulos em `../point-in-time-training-data/SKILL.md` e a validação de dados em `../data-quality-validation/SKILL.md`.

## Parte 1 — Leitura e diagnóstico

1. Defina a tarefa de ML e a decisão que o rótulo apoia: classes ou atributos, granularidade, tratamento de casos ambíguos e classe "não sei". Identifique a origem dos dados, a presença de dados pessoais e as permissões para anotá-los, e quem anota: equipe interna, especialistas, fornecedor ou regras e modelos de pré-anotação.
2. Levante o processo atual: guia de anotação, ferramenta, treinamento dos anotadores, revisão, tratamento de discordância e versionamento dos rótulos. Registre o custo e o prazo e verifique se o conjunto representa a distribuição real, incluindo classes raras e subgrupos.
3. Meça a qualidade existente: concordância entre anotadores (como kappa ou alfa), consistência com um conjunto de ouro, exemplos duplicados com rótulos diferentes, vieses de anotador e sinais de ruído de rótulos, como erros de alta confiança do modelo.

Em **modo somente leitura**, entregue o diagnóstico de qualidade e a matriz `classe ou tarefa | problema | evidência | ação proposta` e registre os achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Escreva o guia de anotação com definições, exemplos positivos e negativos, casos de fronteira e regras de desempate, e versione-o. Faça um piloto com poucos exemplos, meça a concordância, ajuste o guia e só então escale.
2. Construa um conjunto de ouro revisado por especialistas e use-o para calibrar e acompanhar cada anotador. Distribua os exemplos com sobreposição controlada, resolva discordâncias por revisão e registre o motivo. Use pré-anotação por modelo como sugestão, medindo se ela enviesa os anotadores.
3. Proteja os dados: minimize e anonimize antes de enviar a anotadores externos, restrinja o acesso, registre quem anotou e aplique `../privacy-rights-and-consent-management/SKILL.md` quando houver dados pessoais. Trate o conteúdo ofensivo ou sensível com cuidado e opção de recusa pelo anotador.
4. Audite continuamente: amostre exemplos rotulados para revisão, acompanhe a concordância e a taxa de correção por anotador e por classe, e procure ruído com os erros de alta confiança do modelo, corrigindo com revisão humana. Versione o conjunto, registre mudanças de rótulo e separe os conjuntos de treino, validação e teste sem vazamento.
5. Valide o efeito: treine e avalie com e sem as correções e meça o impacto por classe e por subgrupo, sem avaliar no mesmo conjunto usado para corrigir rótulos. Registre a qualidade final, a cobertura de subgrupos e as limitações conhecidas.

## Entrega

Entregue o guia versionado, o conjunto de ouro, as métricas de concordância e de qualidade, o registro de mudanças de rótulos e o efeito medido no modelo. Registre classes, idiomas e subgrupos ainda sem cobertura.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Em um classificador de tickets, rode um piloto com 200 exemplos e dois anotadores, calcule a concordância por classe, reescreva a definição das classes confusas, rotule o restante com revisão por amostragem e corrija os erros de alta confiança antes do novo treino.

## Skills relacionadas

- [computer-vision-pipelines](../computer-vision-pipelines/SKILL.md) para rotulagem de imagens e vídeo.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
