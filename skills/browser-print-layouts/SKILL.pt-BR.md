---
name: browser-print-layouts
description: "Use when implementing print styles and record selection for browser printing. Use para implementar estilos de impressão e selecionar registros a imprimir no navegador."
---

# Layouts de impressão pelo navegador

## Parte 1 — Leitura e planejamento

Identifique páginas, registros selecionados, formatos de papel e informações que o documento impresso deve manter. Defina se o escopo é a página, linhas selecionadas ou todos os resultados filtrados. Em modo somente leitura, entregue o plano de escopo e layout.

## Parte 2 — Implementação e validação

Use estilos de impressão para ocultar controles, preservar cabeçalhos e contexto e ajustar margens e quebras. Use cabeçalhos semânticos nas tabelas e confira a repetição onde suportada. Carregue e autorize os registros pretendidos antes de imprimir, inclusive em exibições paginadas ou virtualizadas. Limite trabalhos grandes e indique falhas antes de abrir o diálogo. Confira prévias em navegadores representativos, com conteúdo longo, múltiplas páginas e contagens de registros. Entregue os estilos, o comportamento do escopo e as evidências.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Imprima faturas selecionadas em duas páginas de uma tabela e confirme que cada fatura selecionada aparece uma vez na prévia.

- [interactive-data-tables-and-grids](../interactive-data-tables-and-grids/SKILL.md)

Em instalação parcial, use verificações equivalentes e registre as pendências.
