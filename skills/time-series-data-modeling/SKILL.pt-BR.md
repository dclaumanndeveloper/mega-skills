---
name: time-series-data-modeling
description: "Use when storing timestamped measurements or rolling up time series across resolutions. Use ao modelar séries temporais, medições atrasadas e agregações por janela."
---

# Modelagem e agregação de séries temporais

## Parte 1 — Leitura e diagnóstico

1. Identifique a chave da série, as unidades, a frequência das medições e a cardinalidade das dimensões. Diferencie instante do evento e instante da ingestão. Defina a identidade da medição e como tratar duplicatas, correções, valores ausentes e contadores que reiniciam.
2. Defina resolução, alinhamento e limites das janelas. Especifique fuso para calendários locais e quais medidas representam amostras, contadores, taxas ou níveis instantâneos. Documente quando a ausência significa desconhecido e quando um zero é observado.
3. Defina atraso esperado, prazo de correção, cobertura mínima e retenção por resolução. Confirme que os dados necessários para corrigir janelas sobrevivem ao prazo acordado. Em modo somente leitura, entregue o modelo e o plano de validação.

## Parte 2 — Implementação e validação

1. Implemente uma série piloto usando o particionamento e os índices adequados ao motor. Preserve o instante de origem e valide unidades e chaves. Controle cardinalidade sem descartar dimensões necessárias às consultas.
2. Modele agregados que possam ser combinados corretamente. Para médias de amostras, preserve soma e contagem em vez de calcular a média de médias. Quando o cálculo depender de duração, defina a ponderação pelo tempo e o tratamento de lacunas. Para percentis, combine distribuições ou estruturas compatíveis quando disponíveis. Registre cobertura e resolução junto ao resultado.
3. Processe atrasos com reexecução idempotente das janelas afetadas. Quando a informação necessária já tiver expirado, sinalize a janela como não recalculável ou restaure uma fonte autorizada. Evite substituir séries ausentes por zero sem uma regra explícita. Valide alterações de retenção com `data-retention-lifecycle`.
4. Compare a saída com os dados brutos em um recorte equivalente. Teste janelas com contagens desiguais, limites de intervalo, reenvio, atraso, lacunas, zero observado e reinício de contador quando aplicável. Meça custo e desempenho por resolução e confira o resultado depois de expirar dados brutos em teste.

Entregue o esquema, as regras de agregação e atraso, a retenção por resolução e as evidências de exatidão e desempenho.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para medições de sensores, grave o instante do evento e o da chegada, aceite dados atrasados, agregue por janelas de tempo e mantenha uma resolução menor para o histórico antigo.

## Skills relacionadas

- [iot-and-embedded-systems](../iot-and-embedded-systems/SKILL.md) para dados de sensores e dispositivos IoT.
- [forecasting-and-anomaly-detection](../forecasting-and-anomaly-detection/SKILL.md) para previsão e anomalias sobre as séries.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
