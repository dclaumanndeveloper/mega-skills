---
name: llm-observability-and-cost-control
description: "Use when instrumenting or auditing LLM calls, agent runs, or RAG pipelines for latency, errors, token usage, and cost. Use ao medir e controlar custos e desempenho em aplicações de IA."
---

# Observabilidade e controle de custos para aplicações de IA

## Parte 1 — Leitura e diagnóstico

1. Leia a integração com modelos, o gateway, as ferramentas, os pipelines RAG e a telemetria existente. Mapeie chamadas diretas, streaming, recuperação de documentos, ferramentas, retentativas e troca de provedor.
2. Defina métricas por fluxo, ambiente e modelo, incluindo latência, tempo até a primeira resposta quando aplicável, erros, tokens e custo. Identifique quais dados vêm do provedor e quais são estimativas. Registre a tabela de preços, sua vigência e as unidades cobradas.
3. Identifique dados sensíveis em prompts, respostas, documentos, argumentos e logs. Defina metadados permitidos, retenção e acesso à telemetria. Estabeleça orçamentos, critérios para alertas e a ação esperada em caso de excesso.
4. Em pedidos de auditoria, entregue a medição de referência, as lacunas com evidências e o plano de instrumentação.

## Parte 2 — Implementação e testes

1. Reutilize o SDK, o gateway ou a infraestrutura de observabilidade existente. Nas chamadas diretas, registre provedor, modelo efetivo, duração, resultado e uso informado. Nos fluxos com agentes e RAG, vincule recuperação, inferência e ferramentas ao rastreamento da execução.
2. Conte separadamente requisições lógicas e tentativas faturáveis. Registre fallback, falha e cancelamento, inclusive em streaming. Quando o provedor não informar o uso, marque o valor como indisponível ou estimado conforme a evidência. Concilie amostras com a cobrança do provedor e registre diferenças de período ou cobertura.
3. Mantenha conteúdo sensível fora da coleta padrão. Use atributos de baixa cardinalidade para métricas e limite a identificação de usuários ao necessário e permitido. Separe a amostragem de traces da contabilização de uso para evitar subestimar custos.
4. Configure painéis e alertas de orçamento, com responsáveis e ação definida. Quando houver limite obrigatório, considere concorrência, atraso da contabilização e comportamento quando a verificação estiver indisponível. Valide a degradação do fluxo com a política adotada.
5. Teste sucesso, retentativa, fallback, cancelamento, métricas de uso ausentes e filtragem de dados. Para agentes e RAG, confira a correlação entre etapas e a soma do custo sem duplicidade. Entregue resultados, painéis ou configuração e limites observados.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para entender por que o custo subiu, registre tokens, latência e erros por rota, agrupe por versão de prompt, identifique a chamada mais cara e defina um orçamento com alerta.

## Referência e skills relacionadas

- [Vercel AI Gateway](https://vercel.com/docs/ai-gateway) para observabilidade e acompanhamento de uso por modelo.
- [agent-evaluation-and-regression](../agent-evaluation-and-regression/SKILL.md) para avaliar qualidade junto com custo e latência.
- [rag-and-grounded-answers](../rag-and-grounded-answers/SKILL.md) para recuperação e respostas citadas.
- [llm-caching-and-invalidation](../llm-caching-and-invalidation/SKILL.md) para reduzir custo com cache de LLM.
- [llm-routing-and-fallback](../llm-routing-and-fallback/SKILL.md) para rotear entre modelos com fallback.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
