---
name: marketing-attribution-analysis
description: "Use when reconciling cross-channel conversion credit, overlapping ad platform claims and marketing attribution models against actual orders. Use para conciliar atribuição de vendas entre canais, conversões duplicadas nas plataformas e modelos de crédito por pedido."
---

# Análise de atribuição de marketing

## Parte 1 — Análise e planejamento

1. Reúna interações autorizadas, relatórios das plataformas e pedidos confirmados. Defina horários, moeda, cancelamentos, permissões de identificação e lacunas.
2. Escolha a fonte oficial e um pedido elegível por chave de transação. Separe estimativas das plataformas, crédito por visualização e trajetórias de cliques verificáveis.
3. Declare janelas, regra para tráfego direto, desempates e canais elegíveis. Alinhe períodos e fusos. Não infira identidade por impressão digital do dispositivo.

Em **modo somente leitura**, grave apenas relatórios. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Una interações permitidas anteriores à venda, descarte eventos tardios ou inelegíveis e preserve a categoria sem atribuição. Separe reivindicações das plataformas das vendas conciliadas.
2. Compare primeiro contato, último clique elegível e crédito linear nos mesmos pedidos. Distribua uma unidade por pedido elegível por modelo, inclusive nos pedidos sem atribuição.
3. Concilie créditos e receita líquida por moeda. Teste sobreposição, reembolsos, IDs ausentes, contatos repetidos e datas-limite. Explique diferenças residuais.
4. Meça a sensibilidade à janela e ao modelo. A atribuição distribui crédito observado. Use estudo controlado separado para medir efeito causal.

## Limites operacionais

Use dados autorizados e confira as opções atuais da conta. Sem acesso, entregue rascunhos locais e indique o que falta validar. Mantenha novas campanhas pausadas. Exija autorização explícita para alterações externas, envio de públicos, ativação ou aumento de gasto. Confirme conta, moeda, teto e período antes de comprometer verba.

## Entrega

Entregue tabela de conciliação, comparação dos modelos, parcela sem atribuição, limites de cobertura e implicações para decisões.

Em revisão ou auditoria completa, gere relatórios técnicos em `.md` e `.pdf` seguindo project-review-router. Em instalação parcial, aplique o fluxo local e renderize o Markdown em PDF com resumo, evidências, severidade, ações e limites. Verifique os dois arquivos.

### Exemplo

Meta e Google reivindicam a mesma venda de 100. Com dois cliques elegíveis, o modelo linear atribui 50 a cada canal e a receita continua 100.

## Skills relacionadas

- [paid-traffic-management](../paid-traffic-management/SKILL.md)
- [marketing-conversion-tracking](../marketing-conversion-tracking/SKILL.md)
- [paid-media-performance-optimization](../paid-media-performance-optimization/SKILL.md)
- [marketing-funnel-optimization](../marketing-funnel-optimization/SKILL.md)
- [product-analytics-instrumentation](../product-analytics-instrumentation/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
