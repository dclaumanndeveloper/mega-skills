---
name: braille-and-tactile-graphics-production
description: "Use when transcribing documents into braille, preparing BRF or PEF for embossers, or designing tactile maps and diagrams. Use para transcrever documentos em braille com Liblouis, preparar arquivos BRF e PEF para impressão em relevo e criar gráficos táteis, mapas e diagramas em SVG."
---

# Produção de materiais em braille e gráficos táteis

Para recuperar, converter e validar a estrutura de equações acessíveis, use [accessible-math-and-scientific-notation](../accessible-math-and-scientific-notation/SKILL.md).

Para adaptar partituras e transcrever notação musical em braille, use [accessible-sheet-music-and-braille-notation](../accessible-sheet-music-and-braille-notation/SKILL.md).

Para planejar a sinalização acessível de um espaço físico e verificar a continuidade das rotas, use [accessible-wayfinding-and-signage](../accessible-wayfinding-and-signage/SKILL.md).

## Parte 1 — Análise e planejamento

1. Confirme público, idioma por trecho, país, finalidade, experiência de leitura e suporte de destino. Consulte a autoridade local e registre o código braille, edição e regras de abreviação. No Brasil, confira a Grafia Braille para a Língua Portuguesa e as normas específicas de cada disciplina.
2. Preserve o original. Confira o texto extraído e o OCR contra a fonte, sobretudo sinais, índices e números. Inventarie títulos, listas, notas, tabelas, fórmulas e figuras com IDs e páginas de origem.
3. Decida com leitores quais relações espaciais exigem relevo e quais dados ficam mais claros em descrição, lista ou tabela. Planeje referências cruzadas entre texto, legendas e pranchas.
4. Identifique impressora, conversor, driver, papel, margens, células por linha, linhas por página, impressão em uma ou duas faces e capacidade gráfica. Confirme formatos aceitos e limites físicos com o fabricante. Sem perfil confirmado, marque a saída como provisória.

Em **modo somente leitura**, preserve originais e configurações. Grave apenas relatórios com `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Selecione a tabela do Liblouis pelo código e idioma confirmados. Registre versão e arquivo da tabela. Teste acentos, números, pontuação e abreviações contra exemplos de referência antes do lote. Isole trechos sem suporte para transcrição especializada.
2. Preserve a estrutura das expressões matemáticas e científicas. Aplique o código específico verificado e confira frações, expoentes, unidades e agrupamentos com transcritor qualificado. Ao dividir tabelas, repita cabeçalhos e mantenha a associação de cada valor com linha e coluna.
3. Use um formatador braille para paginar o texto transcrito. Separe numeração impressa e braille. Exporte BRF com a codificação de células aceita pelo destino ou PEF com células braille Unicode em XML. Evite nova tradução pelo driver. Reabra os arquivos, valide a estrutura e confira largura, altura, quebras e referências.
4. Desenhe pranchas SVG em escala física com orientação, contornos, texturas distinguíveis, chaves breves e legenda. Simplifique detalhes sem perder relações relevantes. Separe camadas densas em pranchas alinhadas. Verifique espaçamento, colisões e rótulos braille após converter para o processo de relevo escolhido.
5. Compare amostras e todos os trechos críticos com a fonte. Use retrotradução apenas como diagnóstico. Com autorização, imprima uma prova em tamanho real e confira pontos, margens, alinhamento entre faces e distinção das texturas pelo tato.
6. Solicite revisão a transcritores qualificados e peça a leitores de braille que localizem uma seção, interpretem valores e sigam trajetos pertinentes. Registre erros por ID, corrija e repita os testes. Sem prova física ou leitores, declare cada validação pendente.

## Entrega

Entregue os arquivos solicitados em BRF, PEF e SVG conforme compatibilidade, fontes editáveis, perfil de impressão, tabelas usadas e mapa de páginas. Diferencie verificações digitais, provas físicas e aprovações humanas. Liste artefatos indisponíveis.
Em revisão ou auditoria completa, gere relatório técnico em `.md` e `.pdf` conforme project-review-router. Se indisponível, renderize o Markdown em PDF com resumo, evidências, severidade, ações e limites. Confira os dois arquivos.

### Exemplo

Se os nomes de ruas encobrirem cruzamentos, use chaves curtas e uma legenda separada. Peça ao leitor que siga a rota na prova em relevo.

## Skills relacionadas

- [plain-language-and-easy-read-production](../plain-language-and-easy-read-production/SKILL.md)
- [accessible-course-audit-and-remediation](../accessible-course-audit-and-remediation/SKILL.md)
- [ebook-layout-and-publishing](../ebook-layout-and-publishing/SKILL.md)
- [textbook-and-educational-workbook-production](../textbook-and-educational-workbook-production/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
