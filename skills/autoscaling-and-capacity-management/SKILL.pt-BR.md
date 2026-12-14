---
name: autoscaling-and-capacity-management
description: Use when sizing service replicas, designing autoscaling policies, or implementing and validating automatic scaling of APIs and workers. Use também para dimensionar réplicas, revisar políticas de autoscaling e testar escalonamento automático de APIs e workers.
---

# Escalonamento automático de serviços

Dimensione a capacidade, proponha políticas e implemente testes no ambiente autorizado. Preserve as metas do serviço e a capacidade das dependências.

**Modo de execução:** em pedidos de revisão ou auditoria, permaneça em modo somente leitura (sem editar arquivos, alterar CI, fazer deploy ou executar mudanças no ambiente) e entregue apenas diagnóstico e plano priorizado. Avance para modo implementação somente quando o pedido autorizar alterações explicitamente.

## Dimensionar

- Identifique plataforma, workload, tráfego, sazonalidade, capacidade medida por réplica, inicialização e tempo de provisão. Use [load-and-capacity-testing](../load-and-capacity-testing/SKILL.md) e [slo-and-error-budget](../slo-and-error-budget/SKILL.md) como referências.
- Defina réplicas mínimas e máximas com margem para picos. Considere quotas, orçamento e os limites de conexão, concorrência e vazão do banco, broker e serviços externos. Inclua no cálculo pools, concorrência por processo e sobreposição durante deploys. Registre a base de medição e as incertezas.
- Escolha sinais com relação demonstrável com a demanda. Para APIs, avalie requisições em voo ou utilização quando representativa. Para workers, avalie idade e profundidade da fila, taxa de chegada e processamento. Verifique se a plataforma consegue observar os sinais quando não houver réplicas antes de habilitar escala a zero.

## Implementar

- Versione a política usando os recursos da plataforma. Configure estabilização, limites de variação e comportamento para métrica indisponível. Verifique a interação entre autoscaling, limites de infraestrutura e políticas de implantação.
- Ao aumentar capacidade, aguarde prontidão antes de encaminhar tráfego. Ao reduzir, pare de aceitar novas tarefas, drene trabalho em andamento e confirme mensagens somente após persistir o resultado. Garanta que trabalho interrompido possa ser retomado ou reentregue com idempotência.
- Preserve isolamento, credenciais e configuração por ambiente. Ative a política no destino autorizado e confirme limites efetivos. Quando o provedor já controla as réplicas, use os controles compatíveis e registre as limitações.

## Testar e entregar

- Em teste, reproduza subida e queda de demanda, atraso de inicialização, indisponibilidade da métrica e saturação de uma dependência. Confira quantas réplicas foram solicitadas, quantas ficaram prontas, tempo de reação, erros, latência, atraso de fila e uso das dependências. Verifique se a redução preserva as tarefas em andamento.
- Compare com a linha de base e confirme recuperação e reversão. Entregue dimensionamento, configuração, resultados, monitoramento e verificações pendentes por ambiente, reportando achados no esquema mínimo `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Em instalações parciais, se alguma skill irmã referenciada não estiver instalada localmente, aplique a verificação mínima equivalente e registre o que ficou fora de escopo ou pendente em vez de falhar.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se um worker RabbitMQ acumular mensagens antigas, calcule o máximo de réplicas pela concorrência que o banco suporta. Teste se escalar reduz o atraso sem saturar as conexões. Na redução, verifique que os workers drenam mensagens ou permitem reentrega segura.

## Skills relacionadas

- [database-connection-pooling](../database-connection-pooling/SKILL.md) para dimensionar conexões com o banco.
- [service-discovery-architecture](../service-discovery-architecture/SKILL.md) para descobrir instâncias que entram e saem.
- [forecasting-and-anomaly-detection](../forecasting-and-anomaly-detection/SKILL.md) para prever a carga que dimensiona a capacidade.
- [sustainable-software-and-carbon-aware-computing](../sustainable-software-and-carbon-aware-computing/SKILL.md) para reduzir o consumo de energia do dimensionamento.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
