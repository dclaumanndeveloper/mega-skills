---
name: incident-monitoring-setup
description: "Use when implementing incident monitoring and actionable alerts in a project or integrating and testing its existing alerting and notification stack (e.g. alerting rules, get notified when production is down, noisy alerts, Slack or paging notifications). Use também para configurar monitoramento de incidentes, regras de alerta e roteamento de notificações (p. ex.: regras de alerta, ser avisado quando produção cair, alertas barulhentos, notificações no Slack ou plantão). Use para criar monitoramento de fila atrasada e avisar quando um serviço cai."
---

# Monitoramento de incidentes no projeto

Implemente regras, roteamento e instruções de resposta no repositório. Use a stack existente quando compatível. Para um projeto sem observabilidade, use [microservices-observability](../microservices-observability/SKILL.md) como referência para instrumentar e coletar sinais.

## 1. Mapear sinais e destinos

- Detecte stack, ambientes, serviços críticos, indicadores, dashboards, regras e integrações existentes. Identifique quem responde a cada serviço. Reutilize alertas e rotas existentes para evitar notificações duplicadas.
- Vincule cada regra a um impacto observável, como indisponibilidade, aumento persistente de erros, latência, fila atrasada ou falha de um fluxo crítico. Use métricas, logs ou verificações sintéticas conforme o sinal. Defina duração mínima e volume mínimo de eventos quando a métrica for sensível a amostras pequenas.
- Use objetivos do serviço ou medições de referência para definir limiares e janelas. Registre valores provisórios quando faltar histórico. Trate falha do coletor e ausência de dados como condições explícitas, considerando sinais que legitimamente ficam inativos.

## 2. Implementar regras e roteamento

- Versione regras, templates e configuração de roteamento usando o mecanismo adotado pelo projeto. Identifique cada alerta com serviço, ambiente, gravidade, indicador, janela e responsável. Inclua no aviso a condição observada e links para dashboard e procedimento de resposta quando disponíveis.
- Separe ambientes, agrupe sinais correlatos, configure deduplicação e recuperação. Use escalonamento e janelas de manutenção conforme a política do projeto. Preserve sinais independentes que exigem ação própria.
- Configure Slack, Discord, e-mail ou o canal existente conforme o destino autorizado. Guarde tokens e URLs de webhook no gerenciador de segredos. Valide referências sem expor valores. Minimize dados pessoais e detalhes sensíveis no corpo da mensagem.
- Vincule o procedimento de triagem à skill [incident-response](../incident-response/SKILL.md). A entrega do alerta informa o que investigar e quem acionar.

## 3. Verificar e entregar

- Valide a sintaxe e teste regras com séries ou eventos sintéticos. Cubra normalidade, falha sustentada, pico transitório, ausência de dados e recuperação. Confirme que um problema gera o conjunto esperado de alertas.
- Em ambiente de teste, verifique o fluxo de coleta, avaliação, disparo, entrega e resolução no canal autorizado. Separe falhas na regra, no monitor e na integração de envio. Use notificações externas de teste somente para destinos autorizados.
- Entregue alterações versionadas e um relatório com cobertura, critérios, responsáveis, destinos e resultados. Informe quais ambientes tiveram o fluxo verificado e quais dependem de credenciais, infraestrutura ou implantação pendente. Em instalações parciais, se alguma skill irmã referenciada não estiver instalada localmente, aplique a verificação mínima equivalente e registre o que ficou fora de escopo ou pendente em vez de falhar.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se a API responde normalmente enquanto a idade da mensagem mais antiga aumenta, alerte sobre atraso de processamento. Use o limiar e a janela definidos para a fila, agrupe por serviço e ambiente e teste o disparo e a resolução em um destino autorizado.

## Skills relacionadas

- [forecasting-and-anomaly-detection](../forecasting-and-anomaly-detection/SKILL.md) para alertas com limiares adaptativos.
- [on-call-and-operational-readiness](../on-call-and-operational-readiness/SKILL.md) para a qualidade dos alertas e a escala de plantão.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.

Consulte [status-page-and-incident-communications](../status-page-and-incident-communications/SKILL.md).
