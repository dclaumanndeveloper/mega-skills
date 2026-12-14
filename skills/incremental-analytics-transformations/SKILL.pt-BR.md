---
name: incremental-analytics-transformations
description: "Use when routinely updating analytics tables from changed records and verifying parity with a full rebuild (e.g. incremental load, process only new or changed rows, deletes and updates, compare with full refresh). Use ao projetar ou revisar transformações incrementais para analytics (p. ex.: carga incremental, processar só linhas novas ou alteradas, exclusões e atualizações, comparar com recarga completa)."
---

# Transformações incrementais para analytics

## Parte 1 — Leitura e diagnóstico

1. Defina o grão e a chave da saída. Inventarie fontes, junções, agregações e dependências que podem alterar dados já publicados. Registre como detectar inclusões, alterações e exclusões, incluindo mudanças em dimensões e valores que chegam atrasados.
2. Defina um ponto lógico de leitura e um cursor confiável. Diferencie data de negócio, modificação e ingestão. Verifique como desempatar posições iguais e o que pode chegar fora da janela consultada. Uma janela de releitura cobre o atraso previsto, mas precisa de uma estratégia para registros ainda mais antigos e exclusões que não aparecem na fonte.
3. Defina como descobrir o conjunto afetado, incluindo as chaves ou partições anteriores e novas quando um registro mudar de categoria ou período. Escolha entre atualização por chave, substituição de partição e reconstrução mais ampla conforme a dependência. Em modo somente leitura, entregue o mapa de impacto e os casos de teste.

## Parte 2 — Implementação e validação

1. Fixe o intervalo e as versões de entrada antes de calcular. Resolva duplicatas pela ordem confiável da fonte. Quando houver movimento entre grupos, derive o impacto tanto do estado anterior quanto do atual. Recalcule as agregações afetadas com todos os registros pertinentes. Remova linhas ou grupos que deixaram de existir conforme o contrato da saída.
2. Grave com a garantia transacional ou versionada do destino. Só avance o checkpoint após a confirmação da saída. Se checkpoint e saída não puderem ser gravados na mesma transação, use identidade estável de execução e reconcilie seu resultado antes de repetir. Impeça que uma tentativa antiga sobrescreva uma versão mais nova.
3. Compare a transformação incremental com um recálculo completo em saída isolada, usando o mesmo ponto lógico e as mesmas versões das regras. Verifique chaves, linhas removidas, medidas e agregados por recorte. Inclua mudança de categoria ou partição, exclusão, chegada fora de ordem, mudança de dimensão e repetição após falha entre gravação e checkpoint.
4. Meça volume processado, tempo, custo e atraso. Quando a mudança não puder ser identificada com confiança, delimite o impacto e use `historical-data-backfill` para recomputar o recorte autorizado. Consulte `change-data-capture` para obter mudanças e `data-pipeline-orchestration` para coordenar entradas e publicação.

Entregue a estratégia incremental, o contrato de checkpoint, os critérios de equivalência e os resultados comparados com a reconstrução completa.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para atualizar uma tabela diária só com os registros alterados, defina a chave e a marca de alteração, trate exclusões e compare periodicamente o resultado com uma reconstrução completa.
