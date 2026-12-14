---
name: product-analytics-instrumentation
description: "Use when auditing product analytics, designing a tracking plan, instrumenting product events, or building and validating funnels and dashboards (e.g. event tracking plan, funnel analysis, analytics numbers that do not match the database). Use também para auditar analytics de produto, definir plano de eventos e validar funis e painéis (p. ex.: plano de eventos, análise de funil, métricas do produto que não batem com o banco)."
---

# Instrumentação de analytics de produto

Audite a medição atual e implemente eventos, coleta e painéis de acordo com as decisões que o projeto precisa tomar.

**Modo de execução:** em pedidos de revisão ou auditoria, permaneça em modo somente leitura (sem editar arquivos, alterar CI, fazer deploy ou executar mudanças no ambiente) e entregue apenas diagnóstico e plano priorizado. Avance para modo implementação somente quando o pedido autorizar alterações explicitamente.

## 1. Auditar e planejar

- Detecte SDKs, destinos, schemas, pipelines e painéis existentes. Mapeie fluxos e fontes de verdade. Identifique eventos ausentes, duplicados, sem consumidor ou com definição divergente.
- Versione um plano por evento com nome, versão, finalidade, condição de emissão, origem cliente ou servidor, propriedades permitidas, identidade, chave de deduplicação e responsável. Defina a unidade, população, denominador e janela de cada métrica.
- Classifique os dados e siga os requisitos de consentimento e retenção do projeto. Remova informações pessoais desnecessárias e segredos. Evite coletar texto livre, URLs completas, credenciais e informações de pagamento. Use [data-retention-lifecycle](../data-retention-lifecycle/SKILL.md) quando aplicável.

## 2. Implementar coleta confiável

- Reutilize os SDKs e a infraestrutura disponíveis. Use eventos do cliente para interações observadas na interface e eventos do servidor para resultados confirmados, como um pedido persistido. Para resultados transacionais cuja entrega é necessária, use o mecanismo confiável do projeto, como outbox.
- Use identificador estável por ocorrência de negócio. Mantenha o mesmo identificador em retries e deduplique no destino apropriado. Diferencie hora do evento e hora de ingestão. Trate atraso, ordem, ambientes, tráfego interno e repetição sem alterar os resultados do negócio.
- Separe identidades anônimas e autenticadas conforme a política. Preserve isolamento entre organizações. Se houver experimentos, registre atribuição e exposição conforme [ab-testing-experimentation](../ab-testing-experimentation/SKILL.md).

## 3. Construir e verificar painéis

- Defina funil, denominador, ordem de etapas, regra para repetições, janela e fuso. Versione consultas e configuração de painéis quando a stack permitir. Mostre a cobertura e o atraso de atualização.
- Em ambiente de teste, percorra o fluxo de sucesso e falha, repita a entrega de um evento e confira o payload permitido, o destino e as contagens. Cubra cancelamento ou ausência de consentimento quando aplicável.
- Reconcilie métricas com a fonte de verdade no mesmo recorte, usando ambientes, estados, regras de elegibilidade e janelas equivalentes. Explique diferenças por atraso, consentimento, filtros ou falhas. Registre lacunas sem substituir dados ausentes por zero.

## 4. Entregar

Inclua inventário, plano de eventos, alterações na coleta, consultas ou painéis, evidências de reconciliação e pendências por ambiente, reportando lacunas e divergências no esquema mínimo `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Registre divergências em investigação e links dos painéis quando verificados. Em instalações parciais, se alguma skill irmã referenciada não estiver instalada localmente, aplique a verificação mínima equivalente e registre o que ficou fora de escopo ou pendente em vez de falhar.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para checkout, registre a abertura no cliente e a conclusão após a confirmação do pedido no servidor. Use um identificador estável da conclusão para deduplicar retries. Compare o funil com os pedidos confirmados no mesmo período e na mesma população antes de usar a métrica em um teste A/B.

## Skills relacionadas

- [data-visualization-and-dashboards](../data-visualization-and-dashboards/SKILL.md) para projetar painéis legíveis e corretos.
- [recommendation-and-ranking-systems](../recommendation-and-ranking-systems/SKILL.md) para os eventos que alimentam as recomendações.
- [customer-feedback-and-voice-of-customer](../customer-feedback-and-voice-of-customer/SKILL.md) para combinar feedback com dados de uso.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
