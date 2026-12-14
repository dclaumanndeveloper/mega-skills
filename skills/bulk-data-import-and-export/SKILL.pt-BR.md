---
name: bulk-data-import-and-export
description: "Use when building or reviewing bulk CSV and XLSX data import and export. Use ao planejar, implementar ou revisar importação e exportação de dados em lote."
---

# Importação e exportação de dados em lote

## Parte 1 — Leitura e planejamento

1. Leia os modelos, regras de negócio, permissões, filas e fluxos de arquivos do projeto. Defina entidades, colunas, tipos, versão do formato, limites e convenções de codificação, delimitador, datas e decimais para CSV e XLSX.
2. Para importação, defina chaves de negócio, tratamento de duplicatas, campos atualizáveis, política para linhas inválidas e garantia de atomicidade por lote ou por linha. Defina o conteúdo da prévia e do relatório de erros.
3. Para exportação, defina filtros, escopo por conta, campos permitidos, consistência esperada durante mudanças concorrentes e prazo de disponibilidade do arquivo gerado.
4. Entregue o contrato de entrada e saída, os critérios de aceite e o plano de processamento. Em pedidos de revisão, encerre com o diagnóstico e as ações propostas.

## Parte 2 — Implementação e testes

1. Valide o arquivo e seu formato com bibliotecas da stack. Limite bytes, linhas, células e expansão do XLSX. Leia os dados sem executar fórmulas ou macros. Preserve identificadores com zeros à esquerda e rejeite ambiguidades de formato conforme o contrato.
2. Gere uma prévia sem gravar registros de negócio. Vincule a confirmação ao arquivo e ao mapeamento validados e revalide permissões e regras no processamento. Informe erros por linha e coluna com mensagens que evitem expor dados de outras contas.
3. Processe lotes grandes em segundo plano e com memória limitada. Reutilize as regras de negócio e registre progresso e resultados. Garanta idempotência por operação e restrições de unicidade adequadas. Em processamento parcial, grave o checkpoint de cada bloco junto das alterações ou assegure reprocessamento idempotente.
4. Gere exportações em segundo plano quando o volume exigir. Aplique filtros e permissões no servidor, use paginação estável e respeite a consistência definida. Exporte texto como texto em planilhas e proteja campos controlados pelo usuário contra interpretação como fórmula. Mantenha o arquivo privado, autorize o download e aplique expiração.
5. Teste arquivos pequenos e grandes, formatos inválidos, duplicatas concorrentes, falha parcial, retomada, revogação de permissões e isolamento entre contas. Confira os totais de linhas lidas, aceitas, rejeitadas e exportadas, além dos campos e filtros de amostras.
6. Entregue as alterações, exemplos de arquivos, evidências de teste e instruções de diagnóstico para tarefas interrompidas ou rejeitadas.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para importar clientes por CSV, mostre uma prévia com as linhas inválidas e o motivo, trate duplicatas pela chave de negócio atualizando só os campos permitidos, processe em lotes atômicos por linha e gere um relatório de erros que a pessoa baixa e corrige sem reenviar as linhas corretas.

## Skills relacionadas

- [file-upload-and-object-storage](../file-upload-and-object-storage/SKILL.md) para receber e entregar arquivos.
- [idempotency-and-reconciliation](../idempotency-and-reconciliation/SKILL.md) para recuperação e reprocessamento sem duplicidade.
- [document-extraction-and-validation](../document-extraction-and-validation/SKILL.md) para extrair dados de documentos.
- [entity-resolution-and-record-linkage](../entity-resolution-and-record-linkage/SKILL.md) para vincular registros duplicados.
- [web-scraping-and-data-collection](../web-scraping-and-data-collection/SKILL.md) para coletar dados de sites e APIs públicas.
- [pdf-and-report-generation](../pdf-and-report-generation/SKILL.md) para gerar PDFs e relatórios a partir dos dados.
- [spreadsheet-modeling-and-automation](../spreadsheet-modeling-and-automation/SKILL.md) para modelos e automação dentro da planilha.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
