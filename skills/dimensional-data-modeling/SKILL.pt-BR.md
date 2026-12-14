---
name: dimensional-data-modeling
description: "Use when designing analytics facts, dimensions, or a star schema and validating aggregation across report grains. Use ao modelar fatos e dimensões para relatórios e evitar dupla contagem."
---

# Modelagem dimensional para analytics

## Parte 1 — Leitura e diagnóstico

1. Escolha uma pergunta analítica e documente fontes, métricas e dimensões necessárias. Declare a granularidade de cada tabela em uma frase, como uma linha por item vendido. Defina chaves de origem e diferencie fatos de evento, snapshots periódicos e snapshots acumulativos quando aplicáveis.
2. Classifique medidas aditivas, semiaditivas e não aditivas. Defina como agregar valores monetários, saldos e razões. Mantenha medidas de granularidades diferentes separadas, ou documente uma regra de alocação que preserve o total original. Verifique cardinalidade das junções e relações muitos-para-muitos.
3. Defina dimensões compartilhadas, chaves naturais e substitutas, histórico de atributos e comportamento quando chegam fatos ou dimensões atrasados. Especifique quais atributos podem ser atualizados e quais exigem uma nova versão histórica. Em modo somente leitura, entregue o modelo e o plano de validação.

## Parte 2 — Implementação e validação

1. Monte um esquema estrela piloto para a análise escolhida. Garanta unicidade no grão declarado. Ao associar fatos a uma dimensão com histórico, use a versão válida no instante do fato e garanta que a junção encontre no máximo uma versão. Para uma dimensão ainda ausente, aplique a política documentada, como um membro desconhecido com correção posterior.
2. Implemente cargas repetíveis. Trate dados atrasados e correções sem gerar linhas adicionais para a mesma identidade do fato. Para atributos com histórico do tipo SCD 2, preserve intervalos de vigência sem sobreposição. Defina quando refazer a associação de fatos afetados e como publicar correções de relatórios. Use `temporal-data-modeling` se também precisar consultar o conhecimento disponível na data do registro.
3. Teste unicidade, cobertura da junção, granularidade e totais por dimensões e períodos. Compare com a fonte no mesmo recorte. Inclua pedido com vários itens, devolução quando aplicável, fato atrasado, mudança de dimensão e repetição da carga. Some o total do pedido no grão de pedido e confira que a junção aos itens não o multiplica. Quando houver alocação, reconcilie as parcelas com o total.
4. Registre linhagem, fórmulas e evidências. Consulte `data-quality-validation` para verificações contínuas e `data-lineage-catalog` para a procedência dos campos. Compare desempenho e custo do modelo para consultas representativas antes de ampliar o escopo.

Entregue o esquema estrela, a declaração de granularidade, a matriz de dimensões e métricas, a estratégia de carga e os resultados da reconciliação.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para vendas por produto e cliente, defina o grão da tabela de fatos, crie as dimensões e teste que somar por dimensões diferentes não conta o mesmo valor duas vezes.
