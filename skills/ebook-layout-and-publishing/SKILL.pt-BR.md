---
name: ebook-layout-and-publishing
description: "Use when typesetting manuscripts, designing book covers and interiors, exporting accessible PDF and EPUB 3 or validating Kindle editions with EPUBCheck and Kindle Previewer. Use para diagramar livros digitais, criar capa e miolo, exportar PDF e EPUB 3 acessíveis e preparar e-books para Amazon KDP, Google Play Livros e Apple Books."
---

# Diagramação e produção de livros digitais

Para produzir a edição narrada por capítulos, use [audiobook-production-and-mastering](../audiobook-production-and-mastering/SKILL.md).

Para criar a narrativa em quadros e adaptar a leitura para rolagem vertical, use [comics-and-webtoon-production](../comics-and-webtoon-production/SKILL.md).

Para desenvolver a história e as ilustrações de um livro infantil por faixa etária, use [illustrated-childrens-book-production](../illustrated-childrens-book-production/SKILL.md).

Para criar livros infantis de atividades e páginas para colorir, use [childrens-activity-and-coloring-books](../childrens-activity-and-coloring-books/SKILL.md).

Para desenvolver livros didáticos e apostilas com edições do aluno e do professor, use [textbook-and-educational-workbook-production](../textbook-and-educational-workbook-production/SKILL.md).

Para planejar e fechar uma edição completa de revista ou jornal, use [magazine-and-newspaper-production](../magazine-and-newspaper-production/SKILL.md).

Para produzir livros DAISY ou EPUB 3 com texto e áudio sincronizados, use [daisy-and-synchronized-epub-production](../daisy-and-synchronized-epub-production/SKILL.md).

Para comparar testemunhos e produzir uma edição crítica em TEI/XML, use [digital-scholarly-editions-and-tei](../digital-scholarly-editions-and-tei/SKILL.md).

## Parte 1 — Análise e planejamento

1. Identifique a versão aprovada, idioma, público, canais, formatos e recursos disponíveis. Preserve o original. Inventarie capítulos, notas, tabelas, ilustrações, créditos e links para conferir após a conversão.
2. Prefira EPUB 3 fluido para texto redimensionável. Justifique layout fixo quando a posição relativa dos elementos transmitir significado e confirme suporte em cada loja. Planeje o PDF separadamente com tamanho de página, margens e área útil.
3. Defina hierarquia de títulos, tipografia, contraste, espaçamento e paleta. Esboce capa, folha de rosto, expediente, sumário interativo, abertura de capítulo e uma página complexa. Verifique licenças de imagens e incorporação de fontes.
4. Consulte os requisitos oficiais atuais de cada loja solicitada. Registre fonte, data, formatos aceitos, limites da capa, identificadores e metadados exigidos. Sinalize requisitos não confirmados.

Em **modo somente leitura**, entregue o diagnóstico e o plano sem alterar fontes nem gerar edições. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

## Parte 2 — Implementação e validação

1. Trabalhe em cópia versionada. Mapeie estilos para títulos hierárquicos, listas, citações e tabelas com cabeçalhos. Defina idioma e ordem de leitura. Descreva imagens informativas e marque as decorativas. Preserve a redação aprovada.
2. Crie capa com título e autoria legíveis em miniatura. Exporte variantes por loja. Aplique estilos reutilizáveis ao miolo e gere sumário a partir dos títulos, com âncoras únicas e links de retorno das notas.
3. Gere EPUB 3 com XHTML, CSS, documento de navegação, manifesto e sequência de leitura no OPF. No formato fluido use medidas relativas, imagens responsivas e preferências do leitor. Confira capa interna, idioma, identificador, título e autoria.
4. Exporte PDF marcado com texto selecionável, marcadores, links e fontes licenciadas incorporadas. Verifique paginação, linhas isoladas, páginas vazias, cortes, glifos e ordem das tags.
5. Execute `epubcheck livro.epub`. Corrija erros, examine avisos e repita após cada alteração. Confira acessibilidade com Ace by DAISY quando disponível e teste navegação com leitor de tela. Compare o inventário inicial com cada arquivo.
6. Abra o EPUB no Kindle Previewer para avaliar a conversão do KDP. Teste também nos leitores de destino do Google Play Livros e Apple Books conforme disponíveis. Varie tela, orientação, tema e tamanho de fonte. Verifique tabelas, imagens, sumário e notas.
7. Separe por loja o arquivo aceito para envio, capa, créditos e ficha de metadados. Não invente ISBN nem envie ou publique sem autorização explícita.

## Entrega

Entregue fontes editáveis, comandos de geração, edições e matriz por loja com arquivo, ferramenta, versão, resultado, evidência e pendências. Se faltar conversor ou leitor, indique exatamente o que não foi gerado ou testado. Não declare aprovação da loja com base em validação local.

### Exemplo

Para um manual com tabelas largas, teste um capítulo em tela estreita com fonte ampliada. Divida tabelas por grupos de colunas com cabeçalhos repetidos se necessário, preserve os valores e valide novamente o EPUB e o PDF.

## Skills relacionadas

- [editorial-content-production](../editorial-content-production/SKILL.md)
- [image-production-and-editing](../image-production-and-editing/SKILL.md)
- [media-asset-and-rights-management](../media-asset-and-rights-management/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
