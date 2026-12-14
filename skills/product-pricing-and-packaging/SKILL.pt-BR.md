---
name: product-pricing-and-packaging
description: "Use when defining or changing product pricing and packaging: value metrics, plan tiers, price points, discounts, price tests, and migration of existing customers. Use para definir ou mudar a precificação e a embalagem de um produto: métrica de valor, planos, preços, descontos, testes de preço e migração de clientes existentes."
---

# Precificação e planos de produto

Esta skill trata de **decidir o que cobrar e como empacotar**. A implementação da cobrança fica em [subscription-billing](../subscription-billing/SKILL.md), o acesso e as cotas por plano em [subscription-entitlements-and-quotas](../subscription-entitlements-and-quotas/SKILL.md), a validação por experimento em [ab-testing-experimentation](../ab-testing-experimentation/SKILL.md), a análise do que clientes dizem em [customer-feedback-and-voice-of-customer](../customer-feedback-and-voice-of-customer/SKILL.md) e a decisão de fornecedores em [build-vs-buy-and-vendor-evaluation](../build-vs-buy-and-vendor-evaluation/SKILL.md).

## Parte 1 — Leitura e planejamento

1. Descreva o objetivo da mudança (crescer a base, aumentar a receita por cliente, reduzir o cancelamento, abrir um novo segmento) e as restrições: contratos vigentes, custo de atender, concorrentes e limites legais ou de plataforma.
2. Entenda o valor entregue e quem o percebe: segmentos de clientes, tarefa resolvida, alternativas que eles usam, quanto economizam ou ganham. Use entrevistas, dados de uso e de vendas, em vez de basear o preço só no custo ou na concorrência.
3. Conheça o custo para servir por cliente e por unidade de uso (infraestrutura, suporte, custo de modelos de IA ou de terceiros), para que nenhum plano tenha margem negativa em uso intenso.
4. Levante a situação atual: planos, preços, descontos praticados, conversão, receita por cliente, retenção por plano e o motivo de cancelamento e de rebaixamento.

Em **modo somente leitura**, entregue os achados sobre a estrutura de preços e planos no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar o projeto.

## Parte 2 — Implementação e validação

1. Escolha a métrica de valor: a unidade que cresce com o valor que o cliente recebe (assentos, volume, projetos, resultados) e é simples de entender e de medir. Prefira uma métrica que o cliente consiga prever, para não gerar surpresa na fatura.
2. Desenhe os planos para segmentos distintos, com diferenças claras entre eles (cada degrau resolve um problema maior), poucos níveis, um plano de entrada e um de maior valor, e limites que empurram para o plano superior no momento em que o valor aumenta.
3. Defina os preços com faixas de disposição a pagar (pesquisa de sensibilidade, comparação com alternativas e testes), observando margem, ancoragem e arredondamento, e trate descontos por política (volume, ciclo anual, ONGs) em vez de exceções caso a caso.
4. Valide antes de lançar para todos: teste em novos clientes ou em um segmento, compare conversão, receita por cliente e retenção, conforme [ab-testing-experimentation](../ab-testing-experimentation/SKILL.md), e preste atenção aos limites legais e de transparência sobre preços diferentes para públicos diferentes.
5. Planeje a migração de clientes existentes: respeite contratos e preços anteriores por um período, avise com antecedência, explique o benefício e ofereça um caminho de saída. Alinhe vendas, suporte e financeiro antes do anúncio.
6. Implemente em [subscription-billing](../subscription-billing/SKILL.md) e [subscription-entitlements-and-quotas](../subscription-entitlements-and-quotas/SKILL.md) versionando os planos, e acompanhe conversão, receita por cliente, cancelamentos, rebaixamentos e margem. Revise a estrutura periodicamente.

## Entrega

Entregue o objetivo e as restrições, a análise de valor e de custo, a métrica de valor, a estrutura de planos e preços com justificativa, a política de descontos, o plano de testes, o plano de migração e comunicação e as métricas de acompanhamento.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para um produto cobrado por assento que gera custo alto de IA para poucos clientes, adote uma franquia mensal de uso no plano intermediário, teste com novos clientes por 60 dias, mantenha clientes atuais no preço anterior por 6 meses e acompanhe margem por plano.

## Skills relacionadas

- [subscription-billing](../subscription-billing/SKILL.md) para implementar a cobrança dos planos.
- [subscription-entitlements-and-quotas](../subscription-entitlements-and-quotas/SKILL.md) para limites e acesso por plano.
- [ab-testing-experimentation](../ab-testing-experimentation/SKILL.md) para validar preços com experimento.
- [customer-feedback-and-voice-of-customer](../customer-feedback-and-voice-of-customer/SKILL.md) para ouvir o que os clientes valorizam.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
