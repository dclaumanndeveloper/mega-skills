---
name: paid-media-performance-optimization
description: "Use when analyzing paid media spend, ROAS, CPA, CPC, CAC and pacing to recommend bid and budget changes. Use para analisar gastos, ROAS, CPA, CPC, CAC e ritmo de investimento para otimizar lances e verba."
---

# Otimização do desempenho de mídia paga

## Parte 1 — Análise e planejamento

1. Obtenha gastos, cliques, impressões, conversões, receita atribuída, clientes novos e custo total de aquisição. Alinhe moeda, fuso, janela e modelo de atribuição.
2. Confirme margem, meta de equilíbrio, teto de gastos, atraso de conversão e evidência mínima. Separe coortes imaturas e sinalize dados ausentes.
3. Diferencie falhas de medição de quedas reais. Encaminhe divergências de crédito à análise de atribuição antes de propor cortes.

Em **modo somente leitura**, grave apenas relatórios. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Some totais compatíveis antes de dividir. Calcule CPC por gasto/cliques, CPA por gasto/conversões, ROAS por receita atribuída/gasto e CAC por custo total de aquisição/clientes novos.
2. Use scripts/metrics.py para um agregado. Marque razões indefinidas como indisponíveis. Compare gastos ao plano por data e informe volumes junto às taxas.
3. Segmente por campanha, posicionamento e dispositivo. Priorize uma mudança por vez por impacto, incerteza e reversibilidade. Respeite limites e evite presumir retorno linear.
4. Simule realocações com premissas explícitas. Registre valores atuais e propostos, data de revisão, condições de pausa e reversão. Monitore resultados maduros após autorização.

## Limites operacionais

Use dados autorizados e confira as opções atuais da conta. Sem acesso, entregue rascunhos locais e indique o que falta validar. Mantenha novas campanhas pausadas. Exija autorização explícita para alterações externas, envio de públicos, ativação ou aumento de gasto. Confirme conta, moeda, teto e período antes de comprometer verba.

## Entrega

Entregue tabela de métricas, desvios de ritmo e ações priorizadas com evidências e limites de confiança.

Em revisão ou auditoria completa, gere relatórios técnicos em `.md` e `.pdf` seguindo project-review-router. Em instalação parcial, aplique o fluxo local e renderize o Markdown em PDF com resumo, evidências, severidade, ações e limites. Verifique os dois arquivos.

## Verificação local

`python3 scripts/metrics.py --spend 500 --conversions 20 --revenue 2000`

Use a mesma moeda e período. Para CAC, informe --cost com o custo total de aquisição e --customers com clientes novos. Valores nulos indicam dados insuficientes.

### Exemplo

Com gasto de 500, 20 compras e receita atribuída de 2.000, informe CPA 25 e ROAS 4x. Deixe CAC indisponível sem dados de clientes novos.

## Skills relacionadas

- [paid-traffic-management](../paid-traffic-management/SKILL.md)
- [marketing-conversion-tracking](../marketing-conversion-tracking/SKILL.md)
- [marketing-attribution-analysis](../marketing-attribution-analysis/SKILL.md)
- [advertising-creative-testing](../advertising-creative-testing/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
