---
name: product-analytics-instrumentation
description: Use when auditing product analytics, designing a tracking plan, instrumenting product events, or building and validating funnels and dashboards.
---

# Instrumentação de analytics de produto

Audite a medição atual e implemente eventos, coleta e painéis de acordo com as decisões que o projeto precisa tomar.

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

Inclua inventário, plano de eventos, alterações na coleta, consultas ou painéis, evidências de reconciliação e pendências por ambiente. Registre divergências ainda em investigação e links dos painéis quando verificados.

### Exemplo

Para checkout, registre a abertura no cliente e a conclusão após a confirmação do pedido no servidor. Use um identificador estável da conclusão para deduplicar retries. Compare o funil com os pedidos confirmados no mesmo período e na mesma população antes de usar a métrica em um teste A/B.
