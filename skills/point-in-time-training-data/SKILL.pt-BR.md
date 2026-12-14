---
name: point-in-time-training-data
description: "Use when building or auditing historical machine learning datasets for point-in-time correctness, late data, or label maturity. Use para montar ou auditar datasets históricos de ML, prevenir vazamento temporal e validar a maturidade dos rótulos."
---

# Datasets históricos de ML sem vazamento temporal

## Parte 1 — Leitura e diagnóstico

1. Defina o grão do exemplo, a entidade, o instante da decisão e a população elegível em cada data. Documente fusos, precisão e a regra para dados com o mesmo horário da decisão. Quando a ordem não puder ser comprovada, exclua o empate.
2. Para cada atributo, registre o tempo do fato, o tempo em que cada versão ficou disponível para a inferência e a origem dessa evidência. Considere atrasos de ingestão, publicação e materialização. Verifique se o histórico preserva versões, correções e exclusões. Se a disponibilidade não puder ser reconstruída, marque a cobertura afetada e exclua ou substitua o atributo por uma fonte comprovável.
3. Separe a janela de observação do rótulo do corte dos atributos. Defina início, fim e atraso de confirmação. Identifique exemplos ainda sem acompanhamento suficiente e defina como excluí-los ou representá-los como censurados.

Em **modo somente leitura**, entregue a matriz de fontes e cortes, a cobertura reconstruível e os cenários de validação. Registre achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Faça junções temporais por entidade e exemplo. Considere apenas fatos aplicáveis ao instante da decisão e versões disponíveis naquele corte. Selecione a versão elegível de cada fato com desempate determinístico e respeite exclusões já conhecidas. Calcule agregações com o mesmo corte em todas as fontes.
2. Calcule rótulos separadamente, usando o horizonte e o corte de observação definidos. Classifique a ausência de resultado como rótulo negativo apenas com janela madura e cobertura comprovada da fonte. Com janela incompleta ou partição ausente, mantenha o exemplo pendente ou censurado. Divida treino, validação e teste por tempo e verifique que os rótulos usados no treino já estavam disponíveis no corte simulado de treinamento. Ajuste imputadores e outras transformações aprendidas somente na partição de treino.
3. Teste com dados sintéticos de resultado conhecido. Cubra chegada tardia, correção retroativa, exclusão retroativa registrada depois do corte, ausência de partição de rótulos, empate de horários, falta de histórico, duplicação na junção e rótulo imaturo. Por exemplo, uma contestação registrada dias depois de uma compra pode compor o rótulo de fraude, mas fica fora dos atributos daquela decisão.
4. Verifique uma linha por exemplo, cobertura e ausência de registros futuros nos atributos. Quando houver registros de inferência, compare os atributos reconstruídos com os valores efetivamente servidos. Repita o recorte com as mesmas versões e confira o resultado por chaves e valores ou checksum canônico.

## Entrega e limites

Entregue as transformações e testes, a versão do dataset e o manifesto com fontes e snapshots, versão do código, cortes temporais, definição dos rótulos, critérios de divisão e resultados. Informe atributos descartados, cobertura e verificações pendentes.

Consulte `../machine-learning-development/SKILL.md` para treinamento e `../historical-data-backfill/SKILL.md` para execução operacional de recálculos. Em instalação parcial, use os fluxos equivalentes do projeto e mantenha a validação temporal do dataset.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para prever cancelamento, construa o dataset com cada exemplo no instante da decisão, use apenas atributos disponíveis nesse momento (considerando o atraso de ingestão), separe a janela do rótulo, descarte quem ainda não tem acompanhamento suficiente e valide que um atributo calculado depois não entra no treino.

## Skills relacionadas

- [reproducible-data-sampling](../reproducible-data-sampling/SKILL.md) para amostrar dados de forma reproduzível.

Consulte [ml-feature-serving-and-consistency](../ml-feature-serving-and-consistency/SKILL.md).
