---
name: scientific-article-and-jats-publishing
description: "Use when preparing scientific journal articles, verifying references and DOI metadata, converting manuscripts to JATS XML or assembling OJS and SciELO packages. Use para preparar artigos científicos, conferir referências e DOI, gerar JATS XML e montar pacotes para OJS e SciELO."
---

# Artigos científicos e publicação em JATS XML

Para selecionar estudos e sintetizar evidências em revisão sistemática, use [systematic-review-and-meta-analysis](../systematic-review-and-meta-analysis/SKILL.md).

Para transformar resultados de pesquisa em pôsteres impressos ou digitais de congresso, use [scientific-poster-and-conference-design](../scientific-poster-and-conference-design/SKILL.md).

Para elaborar parecer científico ou responder aos pareceristas, use [scientific-peer-review-and-rebuttal](../scientific-peer-review-and-rebuttal/SKILL.md).

Para preparar projetos de pesquisa conforme editais de fomento, use [research-grant-proposal-and-funding](../research-grant-proposal-and-funding/SKILL.md).

Para acompanhar TCCs, dissertações e teses da pesquisa ao depósito após a defesa, use [academic-thesis-and-dissertation](../academic-thesis-and-dissertation/SKILL.md).

Para comunicar resultados científicos e suas incertezas ao público geral, use [science-communication-and-public-engagement](../science-communication-and-public-engagement/SKILL.md).

Para sintetizar um artigo em uma única imagem para o periódico, use [scientific-graphical-abstract-design](../scientific-graphical-abstract-design/SKILL.md).

Para preparar dados de pesquisa para depósito segundo os princípios FAIR, use [research-data-publishing-and-fair](../research-data-publishing-and-fair/SKILL.md).

## Parte 1 — Análise e planejamento

1. Reúna manuscrito, bibliografia, figuras, suplementos e instruções oficiais do periódico. Registre versão e data das normas, tipo de artigo, idioma, limites, revisão cega, formatos e etapa editorial. Liste requisitos não confirmados.
2. Mapeie seções e declarações obrigatórias. Use introdução, métodos, resultados e discussão quando apropriado. Compare números, unidades, amostras e conclusões entre resumo, texto e tabelas. Encaminhe divergências aos autores.
3. Confira ordem de autoria, contribuições, afiliações e correspondência. Valide dígitos de controle dos ORCID e confirme a associação com cada autor. Não deduza identidade por homônimos.
4. Cruze citações e referências nos dois sentidos. Consulte DOI e registros da editora ou Crossref para comparar título, autoria, ano e veículo. Verifique correções e retratações. Diferencie registro divergente, fonte indisponível e referência sem DOI.
5. Nunca invente resultados, evidências, referências, identificadores, financiamento, conflitos ou aprovações éticas. Confira se a fonte sustenta a afirmação quando o texto estiver disponível. Registre pendências sem declarar fraude por falta de acesso.

Em **modo somente leitura**, examine os materiais e grave apenas relatórios. Não envie conteúdo confidencial a serviços externos. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Trabalhe em cópias versionadas. Aplique o estilo exigido pelo periódico, como ABNT, APA ou Vancouver. Preserve o sentido científico e destaque mudanças substantivas para aprovação dos autores.
2. Selecione a versão e o perfil JATS aceitos. Mapeie periódico, artigo, autores e afiliações em front, seções em body e referências em back. Use IDs únicos e confira cada xref, inclusive destinos em rid com vários IDs.
3. Vincule imagens, legendas, descrições, tabelas estruturadas e equações em MathML ou formato aceito. Confira símbolos, expoentes, notas, chamadas e caminhos dos arquivos. Gere PDF, HTML, DOCX e LaTeX conforme solicitado e compare cada saída ao original.
4. Valide XML com esquema local confiável do perfil escolhido, sem acesso externo a entidades. Execute regras adicionais do destino. Teste DOI incompatível, referência órfã, figura ausente e ID duplicado em cópias descartáveis.
5. Para OJS, monte arquivos e metadados conforme o fluxo do periódico. Na revisão cega, separe a folha de rosto e confira propriedades, comentários, histórico e suplementos. Para SciELO, prepare XML e ativos conforme a versão exigida do SciELO Publishing Schema e valide o pacote.
6. Gere metadados de depósito Crossref separadamente do JATS. Confira DOI atribuído pela editora, URL de destino e campos obrigatórios contra o esquema de depósito. Mantenha rascunhos incompletos bloqueados. Exija autorização explícita para cada submissão, publicação ou depósito e confira o retorno antes de repetir.

## Entrega

Entregue matriz de conformidade, bibliografia verificada com pendências, fontes editáveis, pacotes e resultados por ferramenta e versão. Identifique testes não executados. Em revisão ou auditoria completa, gere relatório técnico em `.md` e `.pdf` seguindo project-review-router. Em instalação parcial, siga este fluxo e renderize o Markdown em PDF com resumo, evidências, severidade, ações e limites. Confira os arquivos e informe falhas de geração.

### Exemplo

Se o DOI resolver para outro artigo, registre a divergência, preserve a referência original e peça confirmação antes de substituir o identificador.

## Skills relacionadas

- [editorial-content-production](../editorial-content-production/SKILL.md)
- [accessible-math-and-scientific-notation](../accessible-math-and-scientific-notation/SKILL.md)
- [digital-scholarly-editions-and-tei](../digital-scholarly-editions-and-tei/SKILL.md)
- [magazine-and-newspaper-production](../magazine-and-newspaper-production/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
