---
name: llm-caching-and-invalidation
description: "Use when implementing or auditing provider prompt-prefix caching or application-level LLM response caching. Use ao reduzir custo e latência de chamadas a modelos com cache e invalidação."
---

# Cache de chamadas e respostas de modelos de IA

## Parte 1 — Leitura e planejamento

1. Mapeie chamadas repetidas, modelos, provedores, versões de prompts, parâmetros, dados recuperados e permissões. Meça latência, tokens e custo antes da mudança.
2. Confirme como o provedor identifica prefixos reutilizáveis e quais regras de escopo, retenção e cobrança se aplicam. Para cache de respostas, defina quais operações podem reutilizar resultados e o prazo aceitável de atualização.
3. Identifique eventos que exigem invalidação, incluindo mudança de modelo, prompt, esquema, fontes e acesso. Em pedidos de auditoria, entregue o mapa de fluxos, os riscos e os critérios de sucesso.

## Parte 2 — Implementação e testes

1. Para cache de prefixos, mantenha estáveis as instruções e os esquemas comuns antes dos dados variáveis, preservando a ordem e o significado do fluxo. Use as opções documentadas pelo provedor e registre tokens em cache quando houver essa métrica.
2. Para cache de respostas, reutilize o armazenamento da aplicação. Derive a chave da entrada e das versões relevantes de modelo, prompt, configuração, contrato e fontes. Inclua o escopo de conta ou usuário conforme a política. Evite armazenar entradas sensíveis em texto claro nas chaves ou registros.
3. Revalide a autorização antes de entregar uma resposta em cache. Quando o acesso ou as fontes mudarem, invalide as entradas dependentes ou confirme a versão e os vínculos com uma fonte atual. Se a validade estiver incerta, trate como ausência de cache. Aplique expiração e evite armazenar falhas, respostas incompletas ou resultados de ações com efeitos externos.
4. Teste acertos e ausências de cache, expiração, troca de versão, atualização e exclusão de documentos e revogação de acesso. Exercite requisições concorrentes quando a implementação consolidar chamadas. Compare latência, custo e qualidade com as mesmas entradas, distinguindo acertos no provedor dos acertos na aplicação.
5. Entregue a política, as evidências e as limitações por fluxo. Documente como invalidar ou desativar o cache.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para um assistente com um prompt longo e fixo, organize o prefixo estável no início para aproveitar o cache do provedor e invalide o cache de respostas quando o prompt ou a base de conhecimento mudar.

## Referência e skills relacionadas

- [OpenAI — Prompt Caching](https://platform.openai.com/docs/guides/prompt-caching) para cache de prefixos e métricas de uso.
- [llm-observability-and-cost-control](../llm-observability-and-cost-control/SKILL.md) para medir latência e custo.
- [rag-and-grounded-answers](../rag-and-grounded-answers/SKILL.md) para versionar fontes e preservar permissões.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
