---
name: secure-mcp-server-development
description: "Use when building an MCP server or auditing and hardening an existing one. Use ao criar ou revisar servidores MCP com controles de identidade, autorização e proteção de dados."
---

# Desenvolvimento seguro de servidores MCP

Para ciclo de vida do cliente MCP e descoberta de ferramentas, use [mcp-client-and-tool-discovery](../mcp-client-and-tool-discovery/SKILL.md).

## Parte 1 — Leitura e diagnóstico

1. Identifique clientes, transporte, SDK, integrações e fronteiras de confiança. Em servidores novos, defina as ferramentas e os recursos necessários. Em servidores existentes, inventarie os handlers, credenciais, operações de leitura e escrita e destinos externos.
2. Para cada operação, descreva entradas, saídas, dados acessíveis, efeitos, permissões e necessidade de confirmação. Identifique a origem da identidade e da organização e onde o servidor deve autorizar cada recurso.
3. Revise autenticação, validação de esquemas, isolamento, tratamento de conteúdo externo, logs e limites de execução. Registre evidências, prioridades e critérios de aceite. Em pedidos de auditoria, encerre após o relatório.

## Parte 2 — Implementação e testes

1. Reutilize um SDK mantido e valide entradas e saídas com esquemas explícitos. Mantenha ferramentas pequenas, com efeitos e erros documentados. Em servidores existentes, preserve contratos compatíveis ou versione mudanças incompatíveis.
2. No transporte remoto, siga a especificação de autorização MCP e valide a identidade antes das operações protegidas. Autorize por ferramenta e recurso, derive o escopo da identidade autenticada e use credenciais restritas para chamadas externas. No transporte local, limite ao necessário as permissões do processo e os diretórios acessíveis.
3. Trate conteúdo de documentos e provedores como dados. Aplique permissões e confirmações fora do texto processado pelo modelo. Valide destinos de saída e limite volume, tempo e concorrência. Evite registrar tokens, segredos e conteúdo sensível.
4. Para operações com efeitos externos, use o mecanismo de confirmação confiável disponível e aplique idempotência quando houver reenvio. Registre a identidade, o recurso, a operação e o resultado conforme a política do projeto.
5. Teste com clientes e dados fictícios. Cubra descoberta e chamada de ferramentas, entradas inválidas, acessos permitidos e negados, isolamento entre usuários, perda de autorização, confirmação e falha de dependências. Em servidores existentes, inclua regressões para os clientes já suportados.
6. Entregue o inventário de ferramentas, a matriz de permissões, as mudanças, as evidências dos testes e as limitações dos clientes e transportes verificados.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Ao criar um servidor MCP que acessa arquivos, exija autenticação, limite cada ferramenta aos diretórios permitidos, valide as entradas e teste que um pedido fora do escopo é recusado.

## Referência e skills relacionadas

- [Anthropic Skills — MCP Builder](https://github.com/anthropics/skills/tree/main/skills/mcp-builder) para planejamento, desenvolvimento e avaliação de servidores MCP. Esta skill acrescenta auditoria de servidores existentes e validação de controles por operação.
- [authorization-and-tenant-isolation](../authorization-and-tenant-isolation/SKILL.md) para permissões por recurso e isolamento entre organizações.
- [secrets-and-credential-management](../secrets-and-credential-management/SKILL.md) para credenciais de integração.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
