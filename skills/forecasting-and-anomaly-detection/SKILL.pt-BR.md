---
name: forecasting-and-anomaly-detection
description: "Use when building or reviewing forecasts (demand, load, revenue) or anomaly detection on time series, including baselines, backtesting, thresholds, seasonality, and monitoring. Use para construir ou revisar previsões (demanda, carga, receita) ou detecção de anomalias em séries temporais: linhas de base, backtesting, limiares, sazonalidade e monitoramento."
---

# Previsão e detecção de anomalias em séries temporais

Esta skill trata de **prever valores futuros e detectar comportamento fora do padrão**. O armazenamento de séries fica em [time-series-data-modeling](../time-series-data-modeling/SKILL.md), o ciclo geral de modelos em [machine-learning-development](../machine-learning-development/SKILL.md), alertas operacionais em [incident-monitoring-setup](../incident-monitoring-setup/SKILL.md) e dimensionamento em [autoscaling-and-capacity-management](../autoscaling-and-capacity-management/SKILL.md).

## Parte 1 — Leitura e planejamento

1. Defina a decisão que a previsão apoia (comprar estoque, dimensionar capacidade, investigar um desvio), o horizonte, a granularidade, o custo de errar para cima e para baixo e a precisão necessária. Sem decisão, não há critério de qualidade.
2. Inspecione a série: tendência, sazonalidade (diária, semanal, anual), feriados e eventos, lacunas, mudanças de nível, valores atípicos e mudanças de definição da métrica. Verifique o fuso horário e como dados atrasados são tratados.
3. Estabeleça linhas de base simples antes de qualquer modelo: último valor, média da mesma hora na semana anterior e média móvel. Qualquer modelo mais complexo precisa vencê-las.
4. Defina a avaliação: backtesting em janelas deslizantes que respeitam a ordem do tempo (nunca embaralhar), métrica adequada (erro absoluto percentual ponderado, erro quadrático ou cobertura de intervalos) e o desempenho por segmento e por horizonte.
5. Para anomalias, defina o que é uma anomalia para o negócio, a tolerância a falsos positivos e a ação esperada quando houver um alerta.

Em **modo somente leitura**, entregue os achados sobre previsões ou detectores existentes no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar o projeto.

## Parte 2 — Implementação e validação

1. Ajuste os modelos mais simples que cabem na série (suavização exponencial, modelos sazonais, regressão com variáveis de calendário) e só então modelos mais complexos, quando houver muitos dados e ganho comprovado no backtesting.
2. Produza intervalos de previsão e não apenas valores pontuais, e verifique a calibração: a faixa de 90% deve conter cerca de 90% dos casos reais.
3. Para detecção de anomalias, compare com a previsão esperada (resíduo), use limiares adaptativos por hora e por dia da semana, exija persistência mínima para evitar alertas isolados e trate manutenções e lançamentos conhecidos como eventos.
4. Revise os alertas com as pessoas que agem sobre eles, ajuste o limiar pela taxa de falsos positivos aceitável e registre cada alerta como confirmado ou falso para melhorar o detector.
5. Monitore o desempenho em produção: erro recente contra o erro do backtesting, deriva da série, mudança de comportamento e retreino programado, com reversão para a linha de base se o modelo piorar.

## Entrega

Entregue o problema e a decisão apoiada, a análise da série, a comparação com as linhas de base, o resultado do backtesting, os intervalos, os limiares dos alertas, o plano de monitoramento e retreino e as limitações conhecidas.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para prever a demanda diária de uma loja, compare o modelo sazonal com a média da mesma semana anterior em 12 janelas de backtesting, entregue intervalos de 90% e faça o alerta de anomalia comparar as vendas reais com a faixa prevista por hora.

## Skills relacionadas

- [time-series-data-modeling](../time-series-data-modeling/SKILL.md) para guardar e agregar as medições.
- [machine-learning-development](../machine-learning-development/SKILL.md) para treino, avaliação e implantação.
- [incident-monitoring-setup](../incident-monitoring-setup/SKILL.md) para encaminhar alertas acionáveis.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
