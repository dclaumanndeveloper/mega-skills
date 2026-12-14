---
name: interactive-data-tables-and-grids
description: "Use when implementing interactive record tables with server pagination, cross-page selection, inline editing, and bulk actions. Use para implementar tabelas interativas com paginação no servidor, seleção entre páginas, edição em linha e ações em lote."
---

# Tabelas de dados interativas

## Parte 1 — Leitura e planejamento

Identifique a chave dos registros, o contrato de consulta, os totais disponíveis, as colunas necessárias e as permissões por linha. Decida se a interação pede uma tabela nativa com controles ou uma grade com navegação por célula. Defina o que acontece com a seleção ao paginar, filtrar ou atualizar. Em modo somente leitura, entregue o contrato de colunas e interações sem editar código.

## Parte 2 — Implementação e validação

1. Reutilize a busca de dados e os componentes do projeto. Mantenha os cabeçalhos de ordenação acessíveis e sincronize filtros e ordem com a URL quando precisarem ser compartilháveis. Use identificadores estáveis, desempate determinístico e descarte respostas de consultas antigas.
2. Mostre se a seleção em lote abrange IDs explícitos ou todos os registros de um filtro. Fixe ou invalide a seleção se o filtro mudar. Confirme ações com consequências indicando o escopo e valide permissões no servidor. Registre o resultado por linha, repita apenas o trabalho pendente após conciliação e preserve edições em caso de conflito.
3. Valide teclado e tecnologia assistiva, telas estreitas, seleção entre páginas, respostas fora de ordem, edição concorrente e falhas parciais em lote. Meça o volume antes de virtualizar e confira o foco ao reciclar linhas. Entregue a implementação, as regras de interação e as evidências.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Selecione todas as faturas pendentes de um filtro e confirme que mudar o filtro não altera silenciosamente os registros de uma ação em lote.

## Skill relacionada

- [frontend-state-and-data-fetching](../frontend-state-and-data-fetching/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre as pendências.
