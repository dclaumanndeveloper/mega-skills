---
name: sustainable-software-and-carbon-aware-computing
description: "Use when measuring and reducing the energy use and carbon emissions of software and infrastructure: measurement, efficient design, region and time selection, workload scheduling, and honest reporting. Use para medir e reduzir o consumo de energia e as emissões de carbono de software e infraestrutura: medição, desenho eficiente, escolha de região e horário, agendamento de cargas e relato honesto."
---

# Software sustentável e computação com consciência de carbono

Esta skill trata de **reduzir o impacto ambiental de executar software**. O custo financeiro fica em [cloud-cost-optimization](../cloud-cost-optimization/SKILL.md), o dimensionamento em [autoscaling-and-capacity-management](../autoscaling-and-capacity-management/SKILL.md), o desempenho do cliente em [frontend-performance-optimization](../frontend-performance-optimization/SKILL.md), a otimização de código em [application-profiling](../application-profiling/SKILL.md) e jobs adiáveis em [scheduled-jobs-and-background-processing](../scheduled-jobs-and-background-processing/SKILL.md).

## Parte 1 — Leitura e planejamento

1. Defina o objetivo e o escopo: redução de emissões, atendimento a uma exigência de cliente ou regulatória, ou economia de energia. Decida o que entra na conta (infraestrutura própria e em nuvem, dispositivos dos usuários, transferência de dados, treinamento e uso de modelos de IA).
2. Levante o consumo: uso de computação, armazenamento e rede por serviço, região e ambiente, e dados do provedor de nuvem sobre emissões. Quando não houver medição direta, estime com fatores de emissão públicos e registre as premissas e a incerteza.
3. Identifique os maiores consumidores: recursos ociosos e superdimensionados, ambientes de teste ligados o tempo todo, jobs em lote, modelos de IA, dados guardados sem uso, páginas e imagens pesadas e tráfego redundante.
4. Reconheça as restrições: latência, residência de dados, disponibilidade e custo, para que a redução de carbono não degrade o serviço nem a conformidade.

Em **modo somente leitura**, entregue os achados sobre consumo e emissões no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar o projeto.

## Parte 2 — Implementação e validação

1. Elimine o desperdício primeiro: desligue o que está ocioso, reduza o tamanho dos recursos, defina validade para ambientes de teste, apague ou mova dados frios e remova funcionalidades e jobs sem uso, conforme [unused-code-and-data-cleanup](../unused-code-and-data-cleanup/SKILL.md).
2. Aumente a eficiência: perfil e otimização dos trechos caros, cache e compressão, consultas e transferências menores, imagens e scripts mais leves no cliente, e modelos menores ou em lotes quando a qualidade permitir.
3. Escolha onde e quando executar: regiões com energia de menor intensidade de carbono quando latência e residência permitirem, e adie cargas flexíveis (processamento em lote, treinamento, backups) para janelas de energia mais limpa, com limite máximo de atraso.
4. Prefira dimensionamento elástico e processadores eficientes para o perfil da carga, e evite reservas muito acima do uso real.
5. Meça antes e depois com a mesma metodologia, separe a redução real da variação de uso, e acompanhe emissões por usuário ou por transação, para que o crescimento não esconda a melhora.
6. Relate com honestidade: inclua o escopo, as premissas e a incerteza, evite alegações sem base (como neutralidade por compensação) e trate emissões e custo juntos no painel de [cloud-cost-optimization](../cloud-cost-optimization/SKILL.md).

## Entrega

Entregue o escopo e a metodologia, o consumo e as emissões estimadas por serviço, as ações priorizadas com economia esperada, as mudanças de região e agendamento, os resultados antes e depois e o relatório com premissas e incertezas.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para um serviço com processamento noturno em lote, desligue os ambientes de teste fora do expediente, mova o lote para a janela do dia em que a rede elétrica é mais limpa com prazo máximo de seis horas e compare as emissões estimadas por transação no mês seguinte.

## Skills relacionadas

- [cloud-cost-optimization](../cloud-cost-optimization/SKILL.md) para custo e emissões juntos.
- [autoscaling-and-capacity-management](../autoscaling-and-capacity-management/SKILL.md) para dimensionar conforme a demanda real.
- [application-profiling](../application-profiling/SKILL.md) para encontrar o código que mais consome.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
