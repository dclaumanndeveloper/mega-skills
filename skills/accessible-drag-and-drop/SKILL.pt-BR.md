---
name: accessible-drag-and-drop
description: "Use when implementing accessible drag and drop or reordering items with keyboard, touch, and pointer alternatives. Use para implementar arrastar e soltar ou reordenar itens com alternativas de teclado, toque e ponteiro."
---

# Arrastar e soltar acessível

## Parte 1 — Leitura e planejamento

Mapeie itens móveis, destinos permitidos, persistência e quem pode mover cada item. Defina comandos equivalentes que dispensem arrastar ou mover o ponteiro com precisão. Em modo somente leitura, entregue o plano de interação e validação.

## Parte 2 — Implementação e validação

1. Reutilize controles existentes ou biblioteca mantida. Ofereça comandos por clique ou toque e acesso por teclado, com rótulos claros, foco visível e anúncios de seleção, movimentação e cancelamento. Preserve o foco no item ou em um destino previsível.
2. Persista movimentos com IDs estáveis e ordenação consistente. Valide permissões e restrições no servidor. Se uma movimentação otimista falhar, restaure ou recarregue a ordem oficial e anuncie o resultado. Cancele interações interrompidas sem gravar mudanças indevidas.
3. Teste mouse, toque, teclado e tecnologia assistiva, incluindo rolagem, destinos inválidos, cancelamento e concorrência. Entregue a implementação, as regras de interação e as evidências.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Mova um cartão entre colunas por menu e teclado e confira o foco e o anúncio quando a atualização for recusada.

## Skill relacionada

- [accessibility-audit-and-remediation](../accessibility-audit-and-remediation/SKILL.md)

Em instalação parcial, use verificações equivalentes e registre as pendências.
