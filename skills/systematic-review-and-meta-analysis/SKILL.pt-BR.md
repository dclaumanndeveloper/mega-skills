---
name: systematic-review-and-meta-analysis
description: "Use when planning systematic literature reviews, screening studies, documenting PRISMA selection and conducting meta-analysis. Use para revisão sistemática da literatura, triagem de estudos, fluxograma PRISMA e meta-análise de evidências."
---

# Revisão sistemática da literatura e meta-análise

Para elaborar parecer científico ou responder aos pareceristas, use [scientific-peer-review-and-rebuttal](../scientific-peer-review-and-rebuttal/SKILL.md).

## Parte 1 — Análise e planejamento

1. Confirme o tipo de revisão e a pergunta. Use PICO (população, intervenção, comparação e desfecho) para efeitos ou PCC (população, conceito e contexto) para revisão de escopo. Selecione a diretriz de relato aplicável, como PRISMA 2020 ou PRISMA-ScR.
2. Antes da triagem, versione o protocolo com critérios de inclusão e exclusão, desenhos, desfechos, tempos de seguimento, revisores e resolução de conflitos. Registre emendas com data e justificativa. Só declare registro público com comprovante.
3. Escolha bases pertinentes como PubMed, Scopus e SciELO. Adapte descritores, sinônimos e operadores a cada interface. Justifique filtros e teste a recuperação de estudos conhecidos. Inclua literatura cinzenta e rastreamento de citações quando pertinente.
4. Defina a ficha de extração, a ferramenta de risco de viés por desenho e o plano de síntese. Especifique medidas de efeito, modelo, dados ausentes, dependências, subgrupos e análises de sensibilidade antes de examinar resultados.

Em **modo somente leitura**, audite os materiais sem alterar bases, decisões ou protocolos. Grave apenas relatórios. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Execute buscas com acesso autorizado. Registre consulta exata, plataforma, data, filtros e contagem por fonte. Importe BibTeX, RIS e CSV preservando originais e IDs. Liste bases inacessíveis separadamente de buscas sem resultados.
2. Compare DOI, PMID e metadados normalizados. Mantenha um mapa reversível de duplicatas e revise correspondências incertas. Vincule relatos distintos do mesmo estudo sem descartar seguimentos ou contar participantes duas vezes.
3. Faça triagem assistida de títulos e resumos, seguida de texto completo. Registre decisões independentes dos revisores humanos, encaminhe conflitos e mantenha decisões pendentes explícitas. Documente um motivo principal por exclusão em texto completo. Separe relatos não recuperados.
4. Extraia desenho, amostra, grupos, desfechos, tempo, unidades, estimativas e incerteza com página ou tabela de origem. Confira a extração com outro revisor. Nunca invente dados, referências ou avaliações. Identifique valores derivados e fórmulas.
5. Justifique o risco de viés por domínio com evidências, usando por exemplo RoB 2 para ensaios randomizados ou ROBINS-I para intervenções não randomizadas. Diferencie risco de viés de certeza da evidência por desfecho.
6. Combine apenas estudos comparáveis após conferir escalas, direção, variâncias e independência. Trate braços compartilhados e medidas repetidas. Se a combinação for inadequada, apresente síntese narrativa estruturada e explique por quê.
7. Em script reproduzível, documente modelo e estimador, efeitos individuais e combinado, intervalos de confiança, heterogeneidade (I² e, quando aplicável, τ²) e sensibilidade. Gere forest plot. Use funnel plot apenas com estudos suficientes e interprete assimetria sem presumir viés de publicação.
8. Gere o fluxograma PRISMA a partir do histórico. Reconcilie registros, relatos e estudos por etapa. Confira somas de exclusões, IDs e denominadores. Recalcule uma estimativa e compare tabelas e gráficos com a execução registrada.

## Entrega

Entregue protocolo, buscas, mapa de duplicatas, decisões, extração, risco de viés, fluxograma, síntese, scripts e versões conforme o escopo. Informe lacunas e etapas não executadas. Em revisão ou auditoria completa, gere relatório técnico em `.md` e `.pdf` seguindo project-review-router. Em instalação parcial, siga este fluxo e renderize o Markdown em PDF com resumo, métodos, evidências, severidade, ações e limites. Confira os arquivos e informe falhas de geração.

### Exemplo

Dois artigos descrevem o mesmo ensaio em seis e doze meses. Registre dois relatos e um estudo. Use o prazo previsto no protocolo para a análise principal.

## Skills relacionadas

- [scientific-article-and-jats-publishing](../scientific-article-and-jats-publishing/SKILL.md)
- [exploratory-data-analysis-and-statistics](../exploratory-data-analysis-and-statistics/SKILL.md)
- [script-fact-checking-and-source-verification](../script-fact-checking-and-source-verification/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
