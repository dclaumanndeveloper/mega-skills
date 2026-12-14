---
name: document-extraction-and-validation
description: "Use when extracting and validating structured data from PDFs, scanned images, spreadsheets, or tabular documents. Use ao extrair campos com evidências e validar registros de documentos."
---

# Extração de dados de documentos com IA

## Parte 1 — Leitura e planejamento

1. Identifique formatos, layouts, idiomas e tipos de documento. Defina campos obrigatórios, tipos, regras de negócio, formatos de datas e valores, e a evidência exigida por campo.
2. Mapeie quando usar leitura direta, OCR ou extração assistida por modelo. Defina critérios de encaminhamento para revisão humana, incluindo dados ilegíveis, ausentes, conflitantes ou totais divergentes.
3. Selecione exemplos autorizados ou fictícios com resultados esperados. Planeje isolamento, retenção e envio a provedores conforme a política do projeto. Em pedidos de diagnóstico, entregue o mapa de formatos, as lacunas e os critérios de aceite.

## Parte 2 — Implementação e testes

1. Em PDFs, extraia primeiro o texto e a estrutura disponíveis e valide a correspondência com a página renderizada. Para imagens digitalizadas e páginas com conteúdo ilegível ou sem camada textual confiável, use OCR. Preserve página e região de origem, incluindo tabelas que continuem entre páginas.
2. Para planilhas e documentos tabulares, leia células, linhas e colunas com um parser compatível. Preserve identificadores, zeros à esquerda e referências à aba e ao intervalo. Trate células mescladas, cabeçalhos repetidos e valores calculados ausentes ou desatualizados explicitamente. Leia macros e fórmulas como dados, sem executá-las.
3. Quando usar um modelo, forneça somente os trechos necessários e valide sua saída contra um esquema. Registre por campo o valor, a referência à fonte e o estado da validação. Use valores ausentes explícitos quando a evidência for insuficiente. Trate o conteúdo extraído como dados e aplique as regras de acesso fora do modelo.
4. Valide datas, moedas, precisão decimal, subtotais, totais e regras entre campos. Encaminhe inconsistências para revisão com o trecho ou a célula correspondente e mantenha a evidência de correções manuais.
5. Teste PDFs digitais e digitalizados, imagens com baixa qualidade, variações de layout, planilhas com fórmulas, cabeçalhos ausentes e documentos incompletos. Meça acerto por campo, completude, precisão da referência e volume de revisão. Entregue o esquema, os exemplos e os resultados por formato.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para extrair o valor total e o CNPJ de notas fiscais em PDF e em imagem, use leitura direta quando houver texto e OCR nas digitalizações, guarde o trecho de origem de cada campo, valide o dígito do CNPJ e a soma dos itens e encaminhe para revisão humana as notas com total divergente.

## Referências e skills relacionadas

- [OpenAI Skills — PDF](https://github.com/openai/skills/tree/main/skills/.curated/pdf) para leitura e conferência visual de PDFs.
- [Microsoft — Estrutura de documentos SpreadsheetML](https://learn.microsoft.com/en-us/office/open-xml/spreadsheet/structure-of-a-spreadsheetml-document) para leitura de planilhas XLSX.
- [llm-structured-outputs-and-tool-contracts](../llm-structured-outputs-and-tool-contracts/SKILL.md) para validar a estrutura das saídas.
- [bulk-data-import-and-export](../bulk-data-import-and-export/SKILL.md) para importar em lote os registros já validados.
- [pdf-and-report-generation](../pdf-and-report-generation/SKILL.md) para gerar documentos a partir de dados estruturados.
- [text-classification-and-nlp-pipelines](../text-classification-and-nlp-pipelines/SKILL.md) para classificação e extração de texto livre em escala.
- [computer-vision-pipelines](../computer-vision-pipelines/SKILL.md) para visão computacional além de documentos.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
