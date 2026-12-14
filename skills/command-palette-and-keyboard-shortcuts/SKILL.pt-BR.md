---
name: command-palette-and-keyboard-shortcuts
description: "Use when building a searchable command palette or contextual keyboard shortcuts. Use para implementar paletas pesquisáveis de comandos ou atalhos de teclado contextualizados."
---

# Paletas de comandos e atalhos de teclado

## Parte 1 — Leitura e planejamento

Inventarie comandos, escopos, permissões e atalhos do navegador, do sistema e do aplicativo. Defina os comandos de cada contexto e como descobri-los. Em modo somente leitura, entregue a matriz de comandos e conflitos.

## Parte 2 — Implementação e validação

Reutilize os manipuladores e valide permissões na execução. Implemente pesquisa com diálogo acessível e navegação pelos resultados. Ofereça botão visível além do atalho opcional, trate Escape e restaure foco. Preserve digitação, composição por IME e atalhos nativos. Resolva conflitos por prioridade explícita e preserve confirmações de ações com consequências. Teste teclado, anúncios de leitor de tela, permissões, conflitos e ações durante mudanças de rota. Entregue a implementação, o mapa de atalhos e as evidências.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Abra a paleta no painel, pesquise uma fatura pelo teclado e confirme que o atalho preserva a digitação e que Escape restaura o foco.

- [accessibility-audit-and-remediation](../accessibility-audit-and-remediation/SKILL.md)

Em instalação parcial, use verificações equivalentes e registre as pendências.
