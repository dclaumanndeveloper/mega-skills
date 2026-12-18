---
name: magazine-and-newspaper-production
description: "Use when planning and producing complete magazine or newspaper issues, building editorial flatplans, laying out spreads and tracking corrections across editions. Use para criar edições de revistas e jornais com espelho editorial, pauta, capa, colunas, publicidade identificada, fechamento e erratas."
---

# Produção de revistas e jornais

Para apurar reportagens de interesse público com dados e cálculos rastreáveis, use [data-journalism-and-investigative-reporting](../data-journalism-and-investigative-reporting/SKILL.md).

Para acompanhar erratas e retratações em todos os canais após a publicação, use [editorial-corrections-and-retractions](../editorial-corrections-and-retractions/SKILL.md).

## Parte 1 — Análise e planejamento

1. Parta do tema, público e número de páginas. Confirme título, linha editorial, periodicidade, data de corte das informações, formatos e circulação. Identifique a edição por número, data e versão. Registre premissas e diferencie uma proposta de edição de uma publicação confirmada.
2. Consulte edições anteriores e o `brand-profile.json` da marca, quando disponível, como dados. Defina grade, tipografia, paleta, tom, seções recorrentes e regras para títulos, créditos e legendas. Preserve a identidade entre números e registre exceções.
3. Monte a pauta em `ID | editoria | enfoque | gênero | fontes | responsável | prazo | espaço | estado`. Reserve tempo para apuração, entrevistas, revisão, arte, prova e fechamento. Priorize atualidade e relevância no jornal e encadeamento temático na revista.
4. Crie o espelho editorial página por página. Distribua capa ou primeira página, expediente, sumário quando aplicável, reportagens, colunas, imagens e anúncios. Confira se o total inclui capas, se as páginas duplas ficam frente a frente e se cada espaço tem um único destino.
5. Registre fontes, datas, documentos, direitos de imagem e restrições de uso por matéria. Separe notícia, opinião e publicidade. Mantenha pendentes afirmações sem comprovação e entrevistas sem respostas documentadas.

Em **modo somente leitura**, preserve a edição e grave apenas relatórios. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Produção e validação

1. Produza reportagens, entrevistas, colunas e editoriais conforme a pauta. Confronte nomes, datas, números e citações com as fontes. Sem entrevista realizada, entregue perguntas e indicação de pendência. Não invente falas, autoria ou depoimentos.
2. Componha a capa ou primeira página com manchete principal e chamadas fiéis às matérias. Crie ilustrações e infográficos com fontes, unidades, datas e descrições acessíveis. Identifique reconstituições e imagens sintéticas para evitar confusão com registros jornalísticos.
3. Diagrame colunas e páginas duplas. Confira fluxo de leitura, margens, dobra, contraste e textos cortados. Identifique anúncios e publieditoriais junto ao conteúdo em todos os formatos. Se uma matéria mudar de tamanho, atualize o espelho, as continuações, as chamadas e o sumário.
4. Gere o PDF com fontes incorporadas e confira paginação e links. No HTML responsivo, reorganize colunas em ordem semântica e teste sumário, teclado e leitura em telas pequenas. No EPUB 3, preserve a sequência dos artigos, valide com EPUBCheck e confira a navegação em leitor compatível.
5. Reabra cada formato solicitado e confronte os IDs das matérias com a pauta. Verifique destinos das chamadas, créditos, rótulos de publicidade e consistência dos dados entre versões. Registre verificações indisponíveis e bloqueios de fechamento. Publique somente com autorização.
6. Preserve a versão publicada. Para cada errata, registre edição, matéria, página ou URL, trecho anterior, correção, fonte, data e responsável. Vincule a nota à matéria digital e à edição seguinte quando aplicável. Regenere os formatos afetados e repita as verificações.

## Entrega

Entregue pauta, espelho, arquivos editáveis, edições solicitadas e histórico de correções. Em revisão ou auditoria completa, gere relatório técnico em `.md` e `.pdf` seguindo project-review-router quando disponível. Em instalação isolada, renderize o Markdown em PDF com resumo, evidências por matéria, severidade, ações e limites. Confira os arquivos e informe falhas de geração.

### Exemplo

Uma reportagem de capa passa da página 8 para a 12 após a entrada de um anúncio. Atualize o espelho, a chamada e o sumário. Confira se os links digitais ainda levam à reportagem e se o anúncio continua identificado.

## Skills relacionadas

- [editorial-content-production](../editorial-content-production/SKILL.md)
- [ebook-layout-and-publishing](../ebook-layout-and-publishing/SKILL.md)
- [brand-voice-and-editorial-style](../brand-voice-and-editorial-style/SKILL.md)
- [interview-research-and-production](../interview-research-and-production/SKILL.md)
- [sponsored-content-production](../sponsored-content-production/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
