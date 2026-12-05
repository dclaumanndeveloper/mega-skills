---
name: slo-and-error-budget
description: Use when defining reliability indicators and objectives, reporting error budgets, or implementing SLO dashboards, burn-rate alerts, and release checks.
---

# Metas de confiabilidade e orçamento de falhas

Defina indicadores a partir de jornadas críticas e implemente verificações que ajudem a decidir quando corrigir o serviço, ampliar um deploy ou pausar uma release.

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
- Entregue configuração, evidências, decisões por ambiente e pendências de ativação. Registre quais verificações foram executadas e quais dependem de acesso ou integração.

### Exemplo

Para concluir 99,9% dos checkouts elegíveis em até dois segundos em uma janela móvel de 30 dias, conte como bom apenas o checkout confirmado dentro do prazo. Com 100 mil eventos elegíveis, o orçamento é de 100 falhas. Se houver 50 resultados ruins, metade do orçamento foi consumida. Use as janelas de alerta para distinguir um pico breve de uma degradação sustentada.
