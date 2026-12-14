---
name: rich-text-editor-development
description: "Use when building rich text editors with structured documents, safe paste, and editing history. Use para implementar editores de texto rico com documentos estruturados, colagem segura e histórico."
---

# Desenvolvimento de editores de texto rico

## Parte 1 — Leitura e planejamento

Mapeie marcas, blocos e anexos permitidos. Defina o formato oficial, a compatibilidade com documentos antigos e as regras de colagem. Em modo somente leitura, entregue o esquema e o plano.

## Parte 2 — Implementação e validação

Reutilize um editor mantido e seus mecanismos de transação e histórico. Mantenha a barra de ferramentas acessível e preserve seleção e composição por IME. Trate HTML colado como entrada não confiável, retenha apenas nós permitidos e URLs seguras e valide o conteúdo persistido no servidor. Versione o esquema e verifique se documentos antigos preservam seu significado após abrir e salvar. Teste colagem, desfazer e refazer, teclado, IME, recarga e conflitos ao salvar. Entregue a implementação e as evidências.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Cole uma lista formatada, desfaça a colagem, digite via IME e reabra um documento salvo com o esquema anterior.

- [complex-forms-and-multistep-flows](../complex-forms-and-multistep-flows/SKILL.md)

Em instalação parcial, use verificações equivalentes e registre as pendências.
