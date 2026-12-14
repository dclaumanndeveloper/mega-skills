---
name: prompt-versioning-and-release
description: "Use when versioning, validating, releasing, or rolling back prompts for direct LLM calls, agents, and RAG pipelines. Use ao versionar e publicar prompts de aplicações, agentes e pipelines RAG."
---

# Versionamento e publicação segura de prompts

## Parte 1 — Leitura e planejamento

1. Inventarie prompts, mensagens, templates e pontos de uso. Registre variáveis obrigatórias e opcionais, formatos de saída, modelos suportados e consumidores. Para agentes e RAG, inclua instruções por etapa, contratos de ferramentas e formato do contexto recuperado.
2. Identifique a fonte de verdade, os ambientes, a versão ativa e os responsáveis pela publicação. Defina como selecionar uma versão, fixá-la por execução e preservar compatibilidade com conversas ou tarefas já iniciadas.
3. Escolha cenários de avaliação e critérios de avanço e reversão. Inclua qualidade, aderência ao formato, chamadas de ferramentas, latência e custo conforme o fluxo. Em pedidos de auditoria, entregue o inventário, as lacunas e o plano.

## Parte 2 — Implementação e testes

1. Reutilize o repositório ou registro de prompts existente. Publique revisões imutáveis e mova referências por ambiente após validação. Registre versão do prompt, modelo e configuração pertinente na telemetria, com variáveis e conteúdo sensível protegidos.
2. Para chamadas diretas, valide variáveis, limites de entrada e esquema de saída. Para agentes e RAG, teste a composição das etapas, os parâmetros das ferramentas e a fundamentação das respostas. Preserve as permissões no servidor durante a mudança de prompt.
3. Compare a versão ativa e a candidata com os mesmos casos, dados e configurações. Teste entradas incompletas, falha de ferramenta, fontes insuficientes e compatibilidade com modelos e consumidores suportados.
4. Valide a promoção gradual em homologação. Use a versão fixa ao longo de cada execução e mantenha a anterior disponível. Teste a reversão da referência e verifique o tratamento de cache e sessões em andamento. Promova em produção quando a tarefa autorizar.
5. Entregue versões, evidências de avaliação e instruções de promoção e reversão. Registre os cenários e ambientes que ficaram sem verificação.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Ao alterar o prompt de um assistente, versione-o com os parâmetros, valide em um conjunto de avaliação, publique para uma parcela e mantenha a versão anterior para reversão imediata.

## Skills relacionadas

- [agent-evaluation-and-regression](../agent-evaluation-and-regression/SKILL.md) para comparar versões com avaliações reproduzíveis.
- [progressive-delivery](../progressive-delivery/SKILL.md) para critérios de promoção gradual.
- [rag-and-grounded-answers](../rag-and-grounded-answers/SKILL.md) para validar o uso de documentos e citações.
- [ml-model-lifecycle-and-registry](../ml-model-lifecycle-and-registry/SKILL.md) para o ciclo de vida equivalente em modelos de ML.
- [llm-fine-tuning-and-evaluation](../llm-fine-tuning-and-evaluation/SKILL.md) para quando mudanças de prompt não bastam e é preciso adaptar os pesos do modelo.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
