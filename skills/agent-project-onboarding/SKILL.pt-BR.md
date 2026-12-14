---
name: agent-project-onboarding
description: "Use when configuring or migrating repository instructions for coding agents such as Codex, Claude Code, and Cursor. Use ao preparar um projeto para agentes ou migrar instruções entre eles."
---

# Adaptação de projetos para agentes de IA

## Parte 1 — Leitura e diagnóstico

1. Identifique os agentes e versões no escopo, a raiz do projeto e os módulos que exigem instruções próprias. Leia AGENTS.md, CLAUDE.md, regras do Cursor e demais configurações existentes. Consulte a documentação de cada agente para confirmar descoberta, escopo e precedência.
2. Confira no código e no CI os comandos de instalação, build, lint e teste. Identifique convenções, permissões, integrações e pré-requisitos. Registre comandos desatualizados, regras conflitantes e diferenças que afetam a migração.
3. Defina quais regras podem ser compartilhadas e quais dependem do agente ou diretório. Para configuração inicial, proponha o conjunto mínimo de instruções. Para migração, mapeie a origem, o destino e os recursos sem equivalência. Em pedidos de diagnóstico, entregue o mapa sem editar arquivos.

## Parte 2 — Implementação e validação

1. Crie ou atualize os arquivos que cada agente reconhece. Inclua o mapa do projeto, os comandos verificados e orientações específicas que o agente precisa para agir. Vincule a documentação do projeto para detalhes e use instruções por diretório onde o comportamento diferir.
2. Ao migrar, preserve os fluxos dos agentes que continuam em uso e descreva como o agente de destino encontra regras comuns e específicas. Traduza integrações, ferramentas e permissões apenas quando houver equivalência confirmada. Registre diferenças e mantenha credenciais fora dos arquivos versionados.
3. Confira os arquivos, links e comandos. Quando o agente estiver disponível, faça uma sessão nova com uma tarefa representativa na raiz e, quando aplicável, em um módulo com regras próprias. Verifique quais instruções foram carregadas e se os comandos esperados foram usados. Registre separadamente as verificações estáticas e os testes observados por agente.
4. Entregue os arquivos, o mapa de compatibilidade, as evidências e as pendências. Documente onde manter a fonte de verdade ao atualizar instruções comuns.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Em um repositório que só tem instruções para um agente, crie as instruções equivalentes para os demais com os mesmos comandos de build e teste, remova divergências e confirme que cada agente carrega o arquivo esperado.

## Referência e skills relacionadas

- [OpenAI Skills — Migrate to Codex](https://github.com/openai/skills/tree/main/skills/.curated/migrate-to-codex) para migração de instruções e configurações de agentes.
- [technical-documentation-and-maintenance](../technical-documentation-and-maintenance/SKILL.md) para guias técnicos validados.
- [skill-catalog-validation-and-maintenance](../skill-catalog-validation-and-maintenance/SKILL.md) para validar instalação e uso de skills.
- [developer-onboarding-and-knowledge-transfer](../developer-onboarding-and-knowledge-transfer/SKILL.md) para onboarding de pessoas, além de agentes.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
