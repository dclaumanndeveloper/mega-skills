---
name: paid-media-remarketing
description: "Use when building consented retargeting audiences, exclusion rules, recency windows and frequency controls for paid ads. Use para criar públicos de remarketing, janelas de recência, exclusões de compradores e controle de frequência."
---

# Remarketing em mídia paga

## Parte 1 — Análise e planejamento

1. Identifique comportamento, origem, finalidade, base legal, retenção e regras da plataforma. Exclua categorias sensíveis e públicos inelegíveis para publicidade personalizada.
2. Defina entrada, saída, recência, exclusão de compradores, revogação de consentimento e prazos de exclusão. Aplicar hash não concede permissão.
3. Estime alcance elegível após exclusões. Confira tamanho mínimo e se a expansão alcança pessoas fora do grupo pretendido.

Em **modo somente leitura**, grave apenas relatórios. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Monte regras mutuamente exclusivas da janela mais recente à mais antiga. Priorize exclusões. Use IDs sintéticos para validar a composição antes de qualquer sincronização autorizada.
2. Teste limites de tempo, compras atrasadas, visitas repetidas, devoluções, recusas e duplicidades. Remova entradas vencidas e verifique a exclusão em cada destino.
3. Encaminhe os públicos às skills dos canais. Configure limites de frequência disponíveis ou monitore frequência e desgaste com critérios explícitos de pausa.
4. Meça recuperação incremental com um grupo de controle elegível quando viável. Pause a sincronização se os dados de compras ou consentimento estiverem desatualizados.

## Limites operacionais

Use dados autorizados e confira as opções atuais da conta. Sem acesso, entregue rascunhos locais e indique o que falta validar. Mantenha novas campanhas pausadas. Exija autorização explícita para alterações externas, envio de públicos, ativação ou aumento de gasto. Confirme conta, moeda, teto e período antes de comprometer verba.

## Entrega

Entregue matriz de regras, testes sintéticos, evidências de exclusão e agenda de atualização sem listas pessoais.

Em revisão ou auditoria completa, gere relatórios técnicos em `.md` e `.pdf` seguindo project-review-router. Em instalação parcial, aplique o fluxo local e renderize o Markdown em PDF com resumo, evidências, severidade, ações e limites. Verifique os dois arquivos.

### Exemplo

Configure públicos de remarketing para visitantes que saíram sem pagar. Crie janelas de carrinho de 0 a 7 e de 8 a 30 dias completos. Confira se compradores ou visitantes que revogaram consentimento ficam fora de ambas.

## Skills relacionadas

- [paid-traffic-management](../paid-traffic-management/SKILL.md)
- [marketing-conversion-tracking](../marketing-conversion-tracking/SKILL.md)
- [meta-ads-management](../meta-ads-management/SKILL.md)
- [google-ads-management](../google-ads-management/SKILL.md)
- [tiktok-ads-management](../tiktok-ads-management/SKILL.md)
- [privacy-rights-and-consent-management](../privacy-rights-and-consent-management/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
