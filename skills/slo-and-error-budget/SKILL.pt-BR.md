---
name: slo-and-error-budget
description: Use when defining reliability indicators and objectives, reporting error budgets, or implementing SLO dashboards, burn-rate alerts, and release checks. Use também para definir SLIs e SLOs, auditar orçamento de erros e configurar alertas ou gates de release.
---

# Metas de confiabilidade e orçamento de falhas

Defina indicadores a partir de jornadas críticas e implemente verificações que ajudem a decidir quando corrigir o serviço, ampliar um deploy ou pausar uma release.

**Modo de execução:** em pedidos de revisão ou auditoria, permaneça em modo somente leitura (sem editar arquivos, alterar CI, fazer deploy ou executar mudanças no ambiente) e entregue apenas diagnóstico e plano priorizado. Avance para modo implementação somente quando o pedido autorizar alterações explicitamente.

## 1. Definir e medir

- Identifique serviço, ambiente, jornada, responsável e impacto para quem usa. Defina o indicador (SLI), a população elegível, os eventos bons, a fonte, a janela e as regras de exclusão. Em fluxos assíncronos, meça o resultado concluído dentro do prazo quando esse for o compromisso.
- Meça a linha de base. Proponha meta (SLO) e janela com base no impacto e na capacidade observada. Registre se a janela é móvel ou de calendário. Para indicadores por eventos, com N eventos elegíveis, o orçamento é N × (1 − meta), e seu consumo é eventos ruins ÷ orçamento. Para burn rate, divida a proporção de eventos ruins na janela avaliada pela fração de falhas permitida. Trate ausência de tráfego, perda de telemetria e atraso de ingestão como estados explícitos.
- Entregue o relatório com definição, meta, período, volumes, resultado, orçamento usado e restante, cobertura e limitações.

## 2. Implementar métricas, painéis e alertas

- Reutilize [microservices-observability](../microservices-observability/SKILL.md) para instrumentar sinais. Versione consultas e painéis. Mostre meta, eventos bons e ruins, orçamento e burn rate por janela. Use contadores ou agregações que preservem o denominador e evitem duplicatas.
- Configure alertas de consumo rápido e sustentado com janelas longas e curtas que precisem concordar para o disparo quando aplicável. Defina limiares conforme a fração do orçamento consumida em cada janela. Em tráfego baixo, avalie tamanho da amostra e use verificações sintéticas complementares quando adequado. Use [incident-monitoring-setup](../incident-monitoring-setup/SKILL.md) para roteamento e testes de entrega autorizados.
- Teste com séries ou eventos controlados. Cubra período saudável, pico transitório, consumo sustentado, ausência de dados e recuperação. Confira as contagens com a fonte e verifique o painel e os alertas no ambiente autorizado.

## 3. Integrar à revisão de release

- Defina com o responsável quando alertar, pausar ou bloquear a publicação, quais releases têm exceção, quem autoriza e quando a liberação pode voltar. Para falta de evidência, aplique a política do projeto e registre o resultado como pendente. Preserve o fluxo autorizado para correções urgentes de confiabilidade ou segurança.
- Integre o resultado ao caminho real de publicação quando previsto em [release-readiness-review](../release-readiness-review/SKILL.md). Confirme ambiente, janela e atualidade da medição antes da decisão. Teste um candidato que passa e outro que deve pausar ou bloquear segundo a política.
- Entregue configuração, evidências, decisões por ambiente e pendências de ativação, reportando desvios e riscos no esquema mínimo `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Registre quais verificações foram executadas e quais dependem de acesso ou integração. Em instalações parciais, se alguma skill irmã referenciada não estiver instalada localmente, aplique a verificação mínima equivalente e registre o que ficou fora de escopo ou pendente em vez de falhar.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para concluir 99,9% dos checkouts elegíveis em até dois segundos em uma janela móvel de 30 dias, conte como bom apenas o checkout confirmado dentro do prazo. Com 100 mil eventos elegíveis, o orçamento é de 100 falhas. Se houver 50 resultados ruins, metade do orçamento foi consumida. Use as janelas de alerta para distinguir um pico breve de uma degradação sustentada.

## Skills relacionadas

- [engineering-metrics-and-delivery-performance](../engineering-metrics-and-delivery-performance/SKILL.md) para combinar metas de confiabilidade com métricas de entrega.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
