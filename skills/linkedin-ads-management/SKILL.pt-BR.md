---
name: linkedin-ads-management
description: "Use when planning or configuring LinkedIn Ads B2B campaigns, ABM targeting, Matched Audiences, Lead Gen Forms and CRM handoff in Campaign Manager. Use para gerenciar anúncios B2B no LinkedIn Ads, segmentar empresas e cargos, configurar formulários de leads e integrar ao CRM."
---

# LinkedIn Ads para aquisição B2B

## Parte 1 — Análise e planejamento

1. Confirme conta do Campaign Manager, identidade da Página, moeda de cobrança, fuso, permissões para anúncios e leitura de leads, datas aprovadas e teto de gastos.
2. Defina o perfil de cliente ideal (ICP) por região, setor, porte, função, cargo e senioridade. Para marketing baseado em contas (ABM), separe empresas prioritárias da prospecção ampla.
3. Alinhe com vendas os critérios de qualificação por marketing (MQL) e vendas (SQL), responsável, prazo de resposta, ciclo comercial e origem dos valores de vendas fechadas. Defina a meta de custo por lead único (CPL).
4. Escolha captação nativa ou conversão no site. Confira formatos disponíveis, estimativa de alcance, configurações de leilão e políticas da conta. Registre as premissas do orçamento e da faixa de leads esperada.

Em **modo somente leitura**, grave apenas relatórios. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Prepare rascunhos pausados no Campaign Manager. Mapeie objetivo, segmento de empresas, lance, calendário, orçamento e conversão. Confira direitos, exibição móvel, legendas e destino nas prévias de Sponsored Content, Document Ads ou Video Ads.
2. Em Matched Audiences, use apenas fontes permitidas. Confira correspondência de empresas, elegibilidade, expansão e exclusões de clientes, funcionários e leads convertidos. Evite segmentação sensível. Delegue retenção e supressão à skill de remarketing.
3. Configure Lead Gen Forms com campos mínimos, aviso de privacidade, consentimento adequado e link de confirmação. Mapeie IDs da campanha, peça, versão do formulário e resposta para o CRM. Teste reenvios com gravação idempotente e encaminhe falhas a uma fila restrita.
4. Para resultados no site, confira consentimento da Insight Tag e mapeamento da Conversions API. Verifique a regra vigente de deduplicação do LinkedIn antes de enviar a mesma conversão por dois canais. Diferencie formulário enviado, lead qualificado e venda.
5. Em homologação, com contato externo desativado, acompanhe envios sintéticos até a atribuição ao vendedor, MQL, SQL e venda. Teste duplicidades, consentimento revogado e leads sem correspondência. Encaminhe ajustes de distribuição à skill marketing-funnel-optimization.
6. Concilie coortes maduras em uma moeda. Informe leads únicos, CPL, leads distintos por etapa, negócios ganhos sem duplicidade e receita atribuída dividida pelo gasto (ROAS). Sinalize registros sem vínculo e incertezas de atribuição. Diferencie receita de lucro.

## Limites operacionais

Use apenas dados autorizados. Sem acesso, entregue rascunhos locais. Exija autorização explícita para gravações externas, envio de públicos, ativação e aumento de verba. Confirme conta, moeda, teto e datas. Confira a veiculação efetiva, registre como reverter alterações e omita dados pessoais dos relatórios.

## Entrega

Entregue matriz de ICP e ABM, configurações, prévias, mapeamento do formulário ao CRM, evidências dos testes, métricas por coorte e pendências.
Em revisão ou auditoria completa, gere relatórios técnicos em `.md` e `.pdf` seguindo project-review-router. Em instalação parcial, aplique o fluxo local e renderize o Markdown em PDF com resumo, evidências, severidade, ações e limites. Verifique ambos os arquivos.

### Exemplo

Rode `python3 scripts/reconcile.py` para uma campanha fictícia de LinkedIn Ads com respostas repetidas de Lead Gen Forms. Com gasto de R$ 500, espere dois leads, dois MQLs, um SQL e uma venda de R$ 2.000. O CPL é R$ 250 e o ROAS é 4x. Campos monetários terminados em _minor usam centavos. O exemplo local considera um lead principal por negócio.

## Skills relacionadas

- [paid-traffic-management](../paid-traffic-management/SKILL.md)
- [paid-media-remarketing](../paid-media-remarketing/SKILL.md)
- [marketing-conversion-tracking](../marketing-conversion-tracking/SKILL.md)
- [marketing-funnel-optimization](../marketing-funnel-optimization/SKILL.md)
- [marketing-attribution-analysis](../marketing-attribution-analysis/SKILL.md)
- [sponsored-content-production](../sponsored-content-production/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
