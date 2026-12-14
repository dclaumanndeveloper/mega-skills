---
name: historical-data-backfill
description: "Use when a data pipeline needs to fill historical gaps or recompute past periods while regular ingestion continues. Use ao planejar ou executar backfill de dados históricos."
---

# Backfill controlado de dados históricos

## Parte 1 — Leitura e diagnóstico

1. Defina motivo, intervalos, partições, fontes e consumidores. Diferencie o tempo do fato do tempo de ingestão. Confira retenção, lacunas, correções e exclusões da fonte, além da versão das regras que deve valer no recálculo.
2. Registre o ponto lógico de leitura, como snapshot ou watermark suportado. Identifique quais partições ainda recebem alterações e como distinguir dados novos de resultados calculados a partir de uma leitura anterior. Defina orçamento de capacidade, limites de atraso da carga corrente, critérios de aceite e de interrupção.
3. Escolha um recorte piloto. Defina como validar a saída isolada, identificar execução e partição, retomar depois de falha e publicar sem perder mudanças feitas durante o processamento. Se o material histórico estiver incompleto, registre a cobertura e mantenha explícito o que não pode ser reconstruído. Em modo somente leitura, entregue o plano e as evidências disponíveis.

## Parte 2 — Implementação e validação

1. Execute o recorte em uma saída isolada com o mesmo contrato do destino. Registre fontes, versões, ponto de leitura, tentativas e checkpoints. Marque uma partição como concluída apenas depois de gravar e verificar sua saída. Ao retomar, confirme o estado efetivo antes de repetir. Use identidade estável por registro e partição para evitar duplicatas.
2. Compare a saída com a fonte no mesmo recorte e ponto lógico. Confira chaves, contagens, medidas e invariantes, inclusive exclusões. Use `data-quality-validation` para os testes e `cross-system-data-reconciliation` quando a validação cruzar sistemas. Pause ou reduza o backfill se ele ultrapassar os limites da carga corrente.
3. Publique apenas o recorte autorizado e validado. Use o mecanismo transacional ou versionado do destino. Para partições alteradas desde o ponto de leitura, aplique atualizações e exclusões posteriores antes do corte ou use escrita condicional que preserve os registros mais recentes. Se a publicação disputar com outro escritor e não houver forma de assegurar precedência, mantenha a saída isolada até resolver o conflito.
4. Teste falha no meio do lote, retomada, reexecução da mesma partição e escrita tardia durante o backfill. Confirme que a carga corrente e os consumidores mantêm resultados coerentes. Para reverter uma publicação, considere as escritas aceitas depois dela antes de restaurar a versão anterior. Registre os recortes publicados, divergências e relatórios que podem exigir atualização.

Entregue o manifesto de execução, a cobertura histórica, os resultados de reconciliação e os procedimentos de publicação, retomada e reversão.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para recalcular três meses de uma métrica enquanto a carga diária continua, processe por partições em lotes retomáveis, isole a escrita do backfill da produção e compare o resultado com a fonte antes de publicar.

## Skills relacionadas

- [data-pipeline-orchestration](../data-pipeline-orchestration/SKILL.md) para orquestrar a execução dos pipelines.
- [incremental-analytics-transformations](../incremental-analytics-transformations/SKILL.md) para manter transformações analíticas incrementais.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
