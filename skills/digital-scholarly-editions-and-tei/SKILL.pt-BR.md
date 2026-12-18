---
name: digital-scholarly-editions-and-tei
description: "Use when preparing digital scholarly editions, collating manuscript witnesses and encoding a critical apparatus in TEI XML. Use para criar edições críticas digitais, comparar testemunhos manuscritos e codificar variantes e aparato crítico em TEI/XML."
---

# Edições críticas digitais e comparação de manuscritos

## Parte 1 — Análise e planejamento

1. Inventarie cada testemunho (manuscrito, impresso ou cópia) com sigla estável, instituição, cota, datação, proveniência, idioma, direitos, fólios e fac-símiles. Separe fontes consultadas de referências indiretas.
2. Defina o público, a finalidade e o método editorial. Justifique a escolha de um texto-base ou de uma apresentação paralela sem hierarquia. Registre dúvidas de autoria e datação sem preencher lacunas por inferência.
3. Compare uma amostra e documente regras para grafia, abreviações, pontuação, rasuras, acréscimos e trechos ilegíveis. Preserve a transcrição diplomática ao preparar a leitura modernizada.
4. Defina quais variantes entram no aparato, como citar passagens, responsáveis pela revisão e critérios de aceite. Escolha a versão TEI P5 e o perfil ODD ou esquema compatível com os módulos necessários.

Em **modo somente leitura**, examine as fontes e grave apenas relatórios. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Crie XML no namespace `http://www.tei-c.org/ns/1.0`. No teiHeader, descreva fontes, responsáveis, política editorial e histórico de revisões. Cadastre testemunhos em listWit com xml:id únicos e declare o método de aparato em variantEncoding.
2. Identifique passagens, páginas e linhas. Use choice com orig/reg ou abbr/expan para leituras alternativas. Distinga unclear, gap e supplied. Atribua conjecturas ao editor e registre a evidência e a incerteza.
3. Alinhe automaticamente segmentos e palavras em cópias normalizadas, mantendo o vínculo com os originais. Registre ferramenta, versão e parâmetros. Confira divergências nos fac-símiles para separar erros de reconhecimento, omissões e transposições.
4. Para segmentação paralela interna, agrupe variantes em app com rdg e use lem quando houver leitura adotada. Aponte wit para as siglas cadastradas. Vincule notas às passagens e citações às fontes. Encaminhe decisões contestadas para revisão humana.
5. Relacione quebras de página por facs às superfícies ou zonas e mapeie-as aos Canvases IIIF autorizados. Sincronize fac-símile e transcrição lado a lado. Ofereça navegação textual quando a imagem estiver indisponível.
6. Valide o XML com RELAX NG e as regras Schematron do perfil, sem resolver entidades externas. Teste IDs duplicados, referências quebradas, siglas desconhecidas e páginas desalinhadas. Reconstrua leituras por testemunho e compare com as transcrições de origem.
7. Gere HTML, PDF e EPUB conforme solicitado com transformações versionadas. Confira caracteres especiais, ordem de leitura, notas, variantes e links de retorno em cada formato. Execute EPUBCheck no EPUB e registre perdas. Publique apenas com autorização explícita.

## Entrega

Entregue fontes TEI, perfil, tabela de testemunhos, aparato, decisões pendentes, comandos de geração, edições e resultados dos testes executados. Em revisão ou auditoria completa, gere relatório técnico em `.md` e `.pdf` seguindo project-review-router. Em instalação parcial, siga este fluxo e renderize o Markdown em PDF com resumo, evidências, severidade, ações e limites. Confira os arquivos e informe falhas de geração.

### Exemplo

Se A traz “mar” e B traz “mal”, confira os dois fólios. Sem texto-base definido, apresente as leituras atribuídas a A e B sem escolher uma como correta.

## Skills relacionadas

- [digital-collections-and-iiif-publishing](../digital-collections-and-iiif-publishing/SKILL.md)
- [ebook-layout-and-publishing](../ebook-layout-and-publishing/SKILL.md)
- [editorial-content-production](../editorial-content-production/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
