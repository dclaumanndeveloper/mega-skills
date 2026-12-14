---
name: analytics-semantic-layer
description: "Use when reports or tools need shared, versioned analytics metrics or disagree on the value of a metric. Use ao definir e publicar métricas reutilizáveis em uma camada semântica."
---

# Camada semântica e métricas compartilhadas

## Parte 1 — Leitura e diagnóstico

1. Escolha uma métrica e mapeie seus consumidores, responsáveis e fórmulas atuais. Compare os recortes que dão resultados diferentes. Distinga métricas com o mesmo nome que respondem a perguntas diferentes.
2. Defina a especificação de referência com o responsável. Registre fórmula, unidade, granularidade, dimensões permitidas, regras de junção, filtros padrão, calendário e fuso. Para razões, defina numerador, denominador, agregação e tratamento de denominador zero. Para valores monetários, registre moeda e critérios de conversão quando aplicáveis.
3. Defina qual data atribui um fato ao período, como lidar com atraso e estorno e quando um período é considerado fechado. Identifique a revisão da métrica e a versão ou corte dos dados necessários para reproduzir um número publicado. Em modo somente leitura, entregue as divergências, a especificação proposta e os critérios de aceite.

## Parte 2 — Implementação e validação

1. Publique a definição em um artefato versionado que os consumidores possam usar, como modelo semântico, visão ou API de métricas. Reutilize as tabelas e o grão definidos por `dimensional-data-modeling`. Impeça que junções fora do contrato multipliquem fatos e aplique as permissões de dados no ponto de consulta. Registre a linhagem com `data-lineage-catalog`.
2. Migre dois relatórios piloto para a definição comum. Preserve recortes legítimos e remova fórmulas locais equivalentes após validar a troca. Para mudanças incompatíveis, diferencie a versão nova, preserve acesso à anterior durante a transição quando necessário e planeje a retirada com os consumidores.
3. Valide contra a fonte autorizada e uma amostra com totais conhecidos. Compare os relatórios com os mesmos filtros, versão e corte de dados. Inclua estorno atrasado, limite de período, dados ausentes e agregação por dimensões. Se um período fechado for corrigido, confirme o comportamento acordado para o número já publicado e o revisado.
4. Registre o resultado das comparações e as divergências intencionais. Use `data-quality-validation` para checagens de atualização e integridade. Documente o tratamento de dados desatualizados, quem mantém o cálculo e os consumidores ainda pendentes.

Entregue as definições versionadas, a origem dos dados, o registro dos consumidores e as evidências de consistência entre relatórios.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Quando dois relatórios divergem no valor da receita, defina a métrica uma vez na camada semântica, versione-a, aponte os dois relatórios para ela e compare os resultados com a consulta de referência.

## Skills relacionadas

- [dimensional-data-modeling](../dimensional-data-modeling/SKILL.md) para modelar fatos e dimensões.
- [federated-analytics-queries](../federated-analytics-queries/SKILL.md) para consultar várias fontes sem copiá-las.
- [data-visualization-and-dashboards](../data-visualization-and-dashboards/SKILL.md) para apresentar as métricas em gráficos e dashboards.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
