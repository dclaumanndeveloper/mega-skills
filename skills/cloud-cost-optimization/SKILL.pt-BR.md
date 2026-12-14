---
name: cloud-cost-optimization
description: Use when auditing infrastructure spending, estimating savings, or implementing and validating authorized cloud cost optimizations. Use também para auditar custos de infraestrutura em nuvem, estimar economia e otimizar gastos autorizados.
---

# Otimização de custos de infraestrutura

Identifique a origem do gasto, proponha ajustes mensuráveis e preserve as metas de desempenho e confiabilidade do serviço.

**Modo de execução:** em pedidos de revisão ou auditoria, permaneça em modo somente leitura (sem editar arquivos, alterar CI, fazer deploy ou executar mudanças no ambiente) e entregue apenas diagnóstico e plano priorizado. Avance para modo implementação somente quando o pedido autorizar alterações explicitamente.

## 1. Auditar e estabelecer a referência

- Confirme contas, projetos, ambientes, período, moeda e acesso autorizado. Use faturas, exportações de billing e métricas de uso em leitura. Reutilize tags e centros de custo. Marque gastos compartilhados e alocações estimadas.
- Registre se a base inclui impostos, descontos, créditos, preços negociados e compromissos amortizados. Trate períodos incompletos e dados ainda não faturados como provisórios. Compare períodos equivalentes.
- Atribua o custo a quem o gera (showback ou chargeback): marque os recursos com equipe, produto e ambiente, trate o custo compartilhado com uma regra de rateio documentada e publique o custo por equipe para que cada uma responda por ele. Quebre a variação por serviço, unidade de cobrança, volume e preço efetivo. Quando houver dados, calcule custo por unidade relevante, como pedido concluído ou requisição bem-sucedida, e identifique a cobertura. Avalie compute, banco, armazenamento, transferência de dados, logs e recursos temporários conforme a evidência.
- Consulte a tabela e o contrato vigentes para estimar economia. Inclua custos de transição, cobranças mínimas, compromissos, tráfego e efeitos de sazonalidade. Registre pressupostos e apresente faixas quando a estimativa depender de uso futuro.

## 2. Priorizar e aplicar ajustes autorizados

- Registre para cada proposta proprietário, base de comparação, economia estimada, esforço, risco, dependências, condições de aceitação e reversão. Considere a capacidade medida em [load-and-capacity-testing](../load-and-capacity-testing/SKILL.md) e as metas de [slo-and-error-budget](../slo-and-error-budget/SKILL.md).
- Considere redimensionamento, autoscaling, janelas de execução, retenção de logs e remoção de recursos confirmados como ociosos. Use [unused-code-and-data-cleanup](../unused-code-and-data-cleanup/SKILL.md) e [data-retention-lifecycle](../data-retention-lifecycle/SKILL.md) quando a proposta afetar dados. Preserve capacidade de recuperação e requisitos de retenção.
- Aplique mudanças no ambiente autorizado e pelo fluxo normal do projeto. Revise o plano de [infraestrutura como código](../infrastructure-as-code/SKILL.md) quando aplicável. Faça ajustes em etapas e verifique a saúde após cada etapa. Confirme explicitamente exclusões irreversíveis e compromissos financeiros antes de executar.

## 3. Validar e entregar

- Compare desempenho, erros, capacidade e confiabilidade antes e depois em condições comparáveis. Se o ajuste exceder os limites acordados, reverta conforme o plano autorizado.
- Compare custo absoluto e custo unitário em janelas equivalentes. Acompanhe o atraso do faturamento e mantenha a economia como estimada até obter evidência faturada. Registre economia recorrente e efeito líquido após custos de transição, quando mensuráveis.
- Entregue relatório priorizado, fontes, mudanças realizadas, verificações, economia estimada ou observada e pendências, reportando achados no esquema mínimo `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Se solicitado, configure orçamentos e alertas no destino autorizado e valide a entrega. Em instalações parciais, se alguma skill irmã referenciada não estiver instalada localmente, aplique a verificação mínima equivalente e registre o que ficou fora de escopo ou pendente em vez de falhar.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se a fatura do banco subir, compare o volume de operações e o custo por pedido. Se o banco mantiver margem de capacidade nos picos, teste uma configuração menor mantendo as metas do serviço. Verifique latência e erros após a mudança e confirme a economia quando houver uma janela de faturamento comparável.

## Skills relacionadas

- [data-warehouse-cost-governance](../data-warehouse-cost-governance/SKILL.md) para controlar custos de data warehouse.
- [sustainable-software-and-carbon-aware-computing](../sustainable-software-and-carbon-aware-computing/SKILL.md) para medir e reduzir emissões junto do custo.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
