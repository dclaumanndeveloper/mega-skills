---
name: llm-structured-outputs-and-tool-contracts
description: "Use when designing, implementing, or testing structured JSON responses and agent tool input or output contracts. Use ao definir e validar saídas JSON e contratos de ferramentas de IA."
---

# Saídas estruturadas e contratos para ferramentas de IA

Para ciclo de vida do cliente MCP e descoberta de ferramentas, use [mcp-client-and-tool-discovery](../mcp-client-and-tool-discovery/SKILL.md).

## Parte 1 — Leitura e planejamento

1. Mapeie modelos, SDKs, consumidores, ferramentas e esquemas existentes. Para cada resposta ou chamada, identifique os campos, tipos, valores aceitos, regras de negócio e efeitos externos.
2. Defina a fonte de verdade e a política de evolução do contrato. Distinga campos ausentes de valores nulos e registre como lidar com campos desconhecidos e mudanças incompatíveis. Confira o subconjunto de JSON Schema aceito por cada modelo ou provedor.
3. Planeje o comportamento quando houver recusa, truncamento, saída inválida ou falha de ferramenta. Defina quais ações exigem autorização ou confirmação e quais tentativas podem ser repetidas com segurança. Em pedidos de auditoria, entregue o mapa dos contratos, os achados e os critérios de aceite.

## Parte 2 — Implementação e testes

1. Reutilize tipos, esquemas e validadores do projeto. Para respostas JSON, use a saída estruturada do provedor quando suportada e valide no servidor antes de consumir. Separe falhas de leitura, validação do esquema, regras de negócio e estados explícitos do provedor. Em streaming, aguarde o objeto completo antes de usá-lo em decisões ou ações.
2. Para ferramentas, valide o nome, os argumentos e o resultado nas fronteiras da aplicação. Obtenha identidade e permissões de fontes confiáveis. Verifique recurso, escopo e confirmação antes de executar. Proteja dados sensíveis nos resultados entregues ao modelo e nos registros.
3. Trate recusa, saída incompleta, chamadas inválidas e falhas conforme o contrato. Limite retentativas e preserve a idempotência das operações com efeitos. Registre a versão do esquema, o modelo efetivo e a categoria da falha com metadados sanitizados.
4. Teste respostas válidas, campos ausentes ou extras, tipos incorretos, violações de regras de negócio, recusa, streaming interrompido e versões suportadas. Para ferramentas, teste argumentos e resultados inválidos, acesso negado e repetição sem efeito duplicado.
5. Entregue os esquemas, exemplos, evidências e instruções de migração para consumidores afetados. Registre modelos, versões e cenários que ficaram sem verificação.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para uma ferramenta que cria tickets, defina o esquema JSON com campos obrigatórios e valores permitidos, valide a saída do modelo antes de executar, trate recusa, truncamento e JSON inválido com uma nova tentativa limitada e exija confirmação para a ação que altera dados.

## Referência e skills relacionadas

- [OpenAI — Structured Outputs](https://platform.openai.com/docs/guides/structured-outputs) para diferenças entre respostas estruturadas e chamadas de ferramentas.
- [ai-agent-action-approval](../ai-agent-action-approval/SKILL.md) para aprovação de ações com efeitos.
- [api-contract-compatibility](../api-contract-compatibility/SKILL.md) para evolução e verificação de contratos.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
