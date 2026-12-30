---
name: marketing-conversion-tracking
description: "Use when implementing advertising pixels, Google Tag Manager, GA4 imports, Meta Conversions API or TikTok Events API deduplication. Use para configurar pixels de anúncios, GTM, GA4, API de Conversões da Meta e deduplicação de eventos."
---

# Rastreamento de conversões de anúncios

## Parte 1 — Análise e planejamento

1. Inventarie tags, contêineres, conjuntos de dados, integrações de servidor e conversões importadas. Identifique a fonte oficial do pedido pago ou lead qualificado.
2. Defina nome, finalidade, disparo, identificador, horário, moeda, valor, destino e retenção. Separe IDs de teste e produção.
3. Verifique consentimento antes da coleta e do envio. Mantenha segredos no servidor. Exclua dados sensíveis, contatos em texto aberto e parâmetros pessoais de URL.

Em **modo somente leitura**, grave apenas relatórios. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Implemente uma camada de dados versionada e mapeamentos em homologação. Dispare compra apenas após confirmação. Preserve o identificador da transação nas retentativas.
2. Aplique o contrato de deduplicação de cada provedor. Na Meta, use o mesmo nome e ID de evento no navegador e servidor. No GA4 use transaction_id e evite importações primárias duplicadas.
3. Teste aceite, recusa, revogação, recarga, reenvio, pagamento recusado, estorno e retornos atrasados. Inspecione cargas sanitizadas nas prévias e consoles de teste.
4. Concilie pedidos e valores confirmados com eventos aceitos por destino. Registre perdas, duplicidades, atraso e versão de reversão antes de publicar tags.

## Limites operacionais

Use dados autorizados e confira as opções atuais da conta. Sem acesso, entregue rascunhos locais e indique o que falta validar. Mantenha novas campanhas pausadas. Exija autorização explícita para alterações externas, envio de públicos, ativação ou aumento de gasto. Confirme conta, moeda, teto e período antes de comprometer verba.

## Entrega

Entregue mapa de eventos, matriz de consentimento, evidências sanitizadas de testes, conciliação e plano de reversão.

Em revisão ou auditoria completa, gere relatórios técnicos em `.md` e `.pdf` seguindo project-review-router. Em instalação parcial, aplique o fluxo local e renderize o Markdown em PDF com resumo, evidências, severidade, ações e limites. Verifique os dois arquivos.

## Verificação local

`python3 scripts/check_events.py`

O cenário sintético local espera um evento único, uma duplicata e um bloqueio. Confirme separadamente a recepção real no provedor.

### Exemplo

Valide a deduplicação de compras entre o Pixel e a API de Conversões da Meta. Para um pedido pago, envie eventos de teste com o mesmo ID no navegador e servidor. Confira uma conversão e nenhum disparo publicitário após recusa quando exigido consentimento.

## Skills relacionadas

- [paid-traffic-management](../paid-traffic-management/SKILL.md)
- [marketing-attribution-analysis](../marketing-attribution-analysis/SKILL.md)
- [product-analytics-instrumentation](../product-analytics-instrumentation/SKILL.md)
- [privacy-rights-and-consent-management](../privacy-rights-and-consent-management/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
