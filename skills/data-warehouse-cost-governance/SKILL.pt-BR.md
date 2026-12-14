---
name: data-warehouse-cost-governance
description: "Use when attributing or controlling warehouse costs for queries, dashboards, teams, or data pipelines. Use ao medir, atribuir e controlar gastos de data warehouses."
---

# Gestão de custos de data warehouses

## Parte 1 — Leitura e diagnóstico

1. Identifique a plataforma, o modelo de cobrança e os responsáveis pelas cargas. Separe custos de consulta, capacidade provisionada, armazenamento e transferência quando aplicável. Compare a telemetria por trabalho com faturamento na mesma janela e moeda. Diferencie custo observado, estimado e ainda não atribuído.
2. Relacione consultas e trabalhos a equipes e produtos por etiquetas, contas de execução, identificadores de jobs ou linhagem. Quando a capacidade for compartilhada, documente a regra de rateio e reporte ociosidade e consumo sem atribuição. Preserve a distinção entre reduzir consumo de trabalho e reduzir a cobrança efetiva de capacidade contratada.
3. Priorize cargas por gasto, frequência e impacto. Registre metas de latência, atualização, concorrência e exatidão. Capture a referência com volume, horários, estado de cache e perfil da carga. Em modo somente leitura, entregue a atribuição, as estimativas e o plano de validação.

## Parte 2 — Implementação e validação

1. Configure etiquetas, responsáveis, painéis e alertas com os recursos disponíveis. Verifique o atraso do faturamento e a cobertura de atribuição. Use orçamento e limite rígido conforme as garantias do fornecedor e as metas da carga. Quando o limite puder interromper trabalhos, defina quais cargas podem ser adiadas e preserve a capacidade das cargas críticas.
2. Aplique uma melhoria piloto, como reduzir leituras desnecessárias, ajustar materializações ou separar a capacidade de backfill. Reutilize `incremental-analytics-transformations` quando o custo vier de reconstruções recorrentes e `lakehouse-table-maintenance` quando o layout dos arquivos for determinante.
3. Compare antes e depois em condições equivalentes. Separe consultas com e sem cache. Verifique resultados, bytes lidos ou créditos, duração, latência de cauda e tempo de atualização. Inclua custo de armazenamento e manutenção de materializações. Teste a convivência entre painéis, cargas periódicas e backfill.
4. Verifique se a economia aparece no faturamento após a conciliação da janela. Registre custos deslocados, limites de atribuição e condições de reversão. Se o custo observado cair mas a meta de atualização falhar, revise ou reverta o ajuste. Use `cloud-cost-optimization` para despesas mais amplas de infraestrutura.

Entregue a matriz de atribuição, a referência de custo e desempenho, os controles adotados, os resultados comparados e as pendências de faturamento.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se uma consulta de dashboard consome metade do orçamento, atribua o custo à equipe e ao painel, reduza o volume lido com partição e agregação e defina um limite com alerta por equipe.
