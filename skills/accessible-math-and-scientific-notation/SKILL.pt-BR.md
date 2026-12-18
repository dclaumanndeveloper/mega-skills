---
name: accessible-math-and-scientific-notation
description: "Use when authoring or repairing accessible math and scientific notation, recovering equations from images, converting LaTeX, MathML and OMML, or checking screen reader math navigation. Use para criar ou corrigir fórmulas matemáticas acessíveis, reconhecer equações por OCR, converter notação científica e validar leitura e navegação com tecnologias assistivas."
---

# Matemática e notação científica acessíveis

Para preparar artigos científicos e validar JATS XML, use [scientific-article-and-jats-publishing](../scientific-article-and-jats-publishing/SKILL.md).

## Parte 1 — Análise e planejamento

1. Confirme disciplina, público, idioma, convenções decimais, unidades, formatos de saída e combinações de aplicativo e leitor de tela. Preserve os originais. Para material novo, registre a expressão de referência e as hipóteses fornecidas pelo autor.
2. Inventarie fórmulas em linha e em bloco, matrizes, sistemas e notação científica. Registre `ID | localização | fonte | representação | barreira | destino`. Identifique imagens sem equivalente, símbolos incorretos, leitura duplicada e expressões sem navegação interna.
3. Priorize fontes editáveis. Reúna macros, definições, numeração e referências cruzadas. Marque ambiguidades como sinal de menos ou hífen, letra O ou zero e índice ou expoente. Encaminhe dúvidas ao autor sem adivinhar.
4. Planeje verificações por tipo de expressão. Inclua agrupamentos, limites, dimensões de matrizes, potência de dez, unidades e algarismos significativos. Separe fidelidade matemática, aparência e leitura assistiva.

Em **modo somente leitura**, preserve documentos e configurações. Grave apenas relatórios com `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Trabalhe em cópias. Quando só houver imagem, aplique OCR matemático especializado com o contexto da página. Compare a transcrição com o original símbolo por símbolo. Isole trechos incertos antes de convertê-los ou narrá-los.
2. Crie ou converta entre LaTeX, MathML e OMML com ferramentas compatíveis com a direção solicitada. Preserve a fonte editável e registre construções sem suporte. Confira numeradores, denominadores, escopo de raízes, índices, precedência e ordem de linhas e colunas. Evite simplificações algébricas durante a transcrição.
3. Em HTML, use MathML nativo ou configure os recursos de acessibilidade da versão instalada do MathJax. Verifique se cada expressão é anunciada uma vez e continua navegável. Em EPUB 3, inclua MathML no XHTML e declare a propriedade `mathml` nos itens correspondentes do manifesto. Teste no aplicativo de destino.
4. Em DOCX, use equações OMML editáveis. Em PDF marcado, confira a estrutura Formula, a ordem de leitura e a alternativa exigida pelo perfil. Se a navegação interna se perder, informe a limitação e ofereça também uma versão estruturada compatível.
5. Escreva uma leitura verbal que explicite agrupamentos e limites no idioma solicitado. Para narração, gere áudio com voz autorizada e confira contra a fonte. Para braille, encaminhe a estrutura revisada e o código regional à skill especializada. Em avaliações, preserve o enunciado sem revelar a solução.
6. Reabra cada saída e compare sua estrutura com a referência por ID. Verifique a renderização ampliada e percorra frações, expoentes e matrizes com teclado e leitor de tela. Registre versões, resultados, perdas e correções. Refaça os testes afetados. Sem teste assistivo, declare essa validação pendente.

## Entrega

Entregue fontes editáveis, arquivos solicitados, alternativas textuais, narração quando pedida e matriz de resultados por expressão e formato. Informe conversões indisponíveis e divergências que exigem revisão especializada.
Em revisão ou auditoria completa, gere relatório técnico em `.md` e `.pdf` conforme project-review-router. Em instalação parcial, renderize o Markdown em PDF com resumo, evidências, severidade, ações e limites. Confira ambos os arquivos.

### Exemplo

Se a fonte contém `(a+b)/c`, confira se o numerador inclui a soma inteira. A leitura “a soma de a e b, dividida por c” deve corresponder à estrutura navegável.

## Skills relacionadas

Se uma skill relacionada estiver ausente, aplique as verificações equivalentes disponíveis e registre as pendências. Sem suporte ao código braille, encaminhe a transcrição a um especialista.

- [braille-and-tactile-graphics-production](../braille-and-tactile-graphics-production/SKILL.md)
- [accessible-course-audit-and-remediation](../accessible-course-audit-and-remediation/SKILL.md)
- [office-document-accessibility-remediation](../office-document-accessibility-remediation/SKILL.md)
- [pdf-accessibility-audit-and-remediation](../pdf-accessibility-audit-and-remediation/SKILL.md)
- [textbook-and-educational-workbook-production](../textbook-and-educational-workbook-production/SKILL.md)
