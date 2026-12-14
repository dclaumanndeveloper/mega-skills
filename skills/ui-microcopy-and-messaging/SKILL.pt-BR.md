---
name: ui-microcopy-and-messaging
description: "Use when writing interface labels, error recovery messages, feedback, and confirmations for consequential actions. Use para escrever rótulos, mensagens de recuperação de erros, feedback e confirmações de ações com consequências."
---

# Microcopy e mensagens de interface

## Parte 1 — Leitura e planejamento

Inventarie as tarefas do usuário e os textos que orientam decisões. Relacione cada mensagem a gatilho, ação disponível, público e garantia real do sistema. Revise terminologia e ambiguidades em erros, cobranças e ações irreversíveis. Em modo somente leitura, entregue achados e textos propostos sem editar arquivos.

## Parte 2 — Implementação e validação

1. Use rótulos específicos e verbos de ação. Para erros, explique o que ocorreu e indique a ação disponível. Para confirmações, identifique o objeto afetado e a consequência. Em operações pendentes, informe o estado real e mostre sucesso após a confirmação do resultado. Mantenha detalhes técnicos fora da mensagem ao usuário.
2. Integre os textos aos catálogos existentes com frases completas, variáveis e contexto para tradução. Associe erros aos campos e anuncie mudanças de estado com semântica acessível. Preserve textos jurídicos ou financeiros que dependam de aprovação até a revisão do responsável.
3. Valide os textos em contexto, incluindo telas estreitas, traduções longas, teclado e tecnologia assistiva e fluxos de erro, nova tentativa e confirmação. Entregue o inventário de mensagens, as alterações e as evidências.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Ao cancelar uma assinatura, informe a data efetiva, preserve a opção de voltar e confirme a conclusão após a resposta do servidor.

## Skill relacionada

- [internationalization-and-localization](../internationalization-and-localization/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre as pendências.
