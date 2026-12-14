---
name: data-quality-validation
description: Use when diagnosing data quality issues on demand or setting up recurring checks and alerts for databases, files, and data pipelines. Use também para auditar qualidade de dados ou configurar checagens e alertas contínuos em bancos e pipelines.
---

# Qualidade de dados

Verifique se os dados atendem às regras do negócio. Entregue um diagnóstico sob demanda ou implemente verificações contínuas conforme o escopo solicitado.

**Modo de execução:** em pedidos de revisão ou auditoria, permaneça em modo somente leitura (sem editar arquivos, alterar CI, fazer deploy ou executar mudanças no ambiente) e entregue apenas diagnóstico e plano priorizado. Avance para modo implementação somente quando o pedido autorizar alterações explicitamente.

## 1. Identificar fontes e definir regras

- Confirme ambiente, fontes, consumidores, responsável e fluxo de atualização. Detecte a stack e reutilize consultas, testes do dbt ou o mecanismo de validação já adotado. Comece com acesso de leitura e proteja credenciais e dados pessoais.
- Defina cada regra com dados cobertos, chave ou partição, limiar, gravidade e tratamento de exceções. Cubra completude, unicidade, referências, intervalos válidos, regras de negócio e atualidade conforme o domínio.
- Para dados incrementais, diferencie horário do evento, horário de ingestão e prazo esperado. Registre tolerância a dados atrasados, timezone, tratamento de reprocessamentos e comportamento para lotes parciais ou ausentes. Confira se a janela avaliada representa um lote concluído.

## 2. Diagnosticar sob demanda

- Execute as regras no recorte solicitado. Use consultas limitadas ou processamento por partição quando o volume exigir. Indique quando os resultados vierem de amostragem.
- Para cada regra, informe estado, denominador, quantidade de violações e evidência sanitizada. Diferencie violação confirmada, ausência de dados esperados e falha ao executar o teste. Identifique origem provável e recomende próximos passos com base nas evidências.
- Para validação após transferência, use também [database-migration](../database-migration/SKILL.md) para reconciliar origem e destino no mesmo ponto lógico.

## 3. Configurar verificações e alertas

- Versione regras, testes e configuração. Use um executor persistente autorizado e agende a verificação após a conclusão da carga ou no horário acordado. Use identificadores estáveis por regra, fonte e janela para que reprocessamentos não dupliquem resultados.
- Configure alertas pelo canal autorizado com gravidade, janela, contagem, limiar, responsável e procedimento de triagem. Agrupe falhas repetidas, sinalize recuperação e monitore execuções ausentes ou incompletas. Reutilize [incident-monitoring-setup](../incident-monitoring-setup/SKILL.md) quando aplicável.
- Teste dados válidos, violações, atraso, lote ausente e recuperação com dados sintéticos ou um ambiente autorizado. Confirme o disparo e a entrega em um canal de teste autorizado. Se faltar executor ou integração, entregue a configuração e identifique a ativação pendente.

## 4. Entregar

Inclua escopo, regras, resultados, prioridades e responsáveis conhecidos, reportando violações no esquema mínimo `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Para verificações contínuas, informe frequência, última execução confirmada e status dos alertas. Registre correções de dados como ações separadas conforme autorização. Em instalações parciais, se alguma skill irmã referenciada não estiver instalada localmente, aplique a verificação mínima equivalente e registre o que ficou fora de escopo ou pendente em vez de falhar.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Após a carga de pedidos, confira se cada pedido aponta para um cliente válido e se o total corresponde aos itens segundo a regra de descontos e arredondamento. Aguarde a conclusão das cargas de clientes e itens antes de avaliar a partição. Teste uma referência quebrada e verifique se o alerta informa a partição afetada e o responsável sem expor dados do cliente.

## Skills relacionadas

- [data-incident-response](../data-incident-response/SKILL.md) para responder a dados publicados incorretos.
- [product-analytics-instrumentation](../product-analytics-instrumentation/SKILL.md) para instrumentar eventos de produto com qualidade.
- [exploratory-data-analysis-and-statistics](../exploratory-data-analysis-and-statistics/SKILL.md) para a análise estatística depois de validar os dados.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
