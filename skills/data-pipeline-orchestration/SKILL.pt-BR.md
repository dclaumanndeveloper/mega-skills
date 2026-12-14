---
name: data-pipeline-orchestration
description: "Use when an analytics pipeline must run and publish based on the readiness of versioned dataset partitions (e.g. orchestrate ETL jobs, DAGs with dependencies and retries, Airflow-style scheduling, rerun without duplicates). Use ao orquestrar pipelines por dependências de dados e critérios de prontidão (p. ex.: orquestrar jobs de ETL, DAGs com dependências e novas tentativas, agendamento estilo Airflow, reexecutar sem duplicar). Use para agendar cargas de dados recorrentes e monitorar fluxos de ETL."
---

# Orquestração de pipelines por disponibilidade dos dados

## Parte 1 — Leitura e diagnóstico

1. Mapeie o grafo de entradas, transformações e saídas. Identifique responsáveis, granularidade das partições, calendário e fuso. Defina como relacionar partições entre fontes com granularidades diferentes e quais entradas são obrigatórias ou opcionais.
2. Defina prontidão com evidência de publicação completa e válida, como manifesto confirmado, watermark ou versão publicada com verificações aprovadas. Diferencie partição vazia válida, ausente, atrasada e incompleta. Documente prazo de espera, política de exceção e tratamento de correções.
3. Defina os estados de execução e de publicação por partição. Planeje como reproduzir o resultado com versões fixadas das entradas e da transformação. Em modo somente leitura, entregue o grafo, os critérios de prontidão e o plano de testes.

## Parte 2 — Implementação e validação

1. Reutilize o orquestrador do projeto e declare as dependências de cada partição. Trate notificações como sinais para verificar a prontidão na fonte oficial. Antes de executar, valide as entradas obrigatórias e fixe suas versões em um manifesto da execução. Se uma entrada mudar, preserve o manifesto numa retentativa ou abra uma nova revisão conforme a política.
2. Use uma identidade estável por pipeline, partição e revisão. Elimine gatilhos duplicados e coordene execuções que disputem a mesma saída. Reexecute apenas etapas pendentes ou invalidadas e reaproveite resultados somente quando insumos e transformação continuarem compatíveis.
3. Grave saídas intermediárias sem expô-las como completas. Valide a saída e publique-a com uma transição atômica ou versionada. Impeça uma execução antiga de sobrescrever uma revisão mais nova. Registre a origem efetiva dos insumos e diferencie espera, atraso, falha e publicação concluída.
4. Teste o pipeline com duas fontes do mesmo período, uma delas atrasada, notificações duplicadas, erro após gravação parcial, entrada corrigida durante retentativa e reexecução seletiva. Verifique que consumidores leem somente saídas autorizadas para o recorte. Use `data-contract-design-and-validation` para as garantias das entradas e `historical-data-backfill` para recomputações históricas autorizadas.

Entregue o grafo, a política de prontidão, o manifesto de execução, o contrato de publicação e os resultados dos testes.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para um relatório que depende de duas cargas, execute a transformação só quando as duas partições do dia estiverem prontas e validadas, e teste o atraso de uma delas e a reexecução de um dia.
