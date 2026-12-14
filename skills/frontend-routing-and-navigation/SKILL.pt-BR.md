---
name: frontend-routing-and-navigation
description: "Use when implementing web routes, deep links, history, and focus restoration. Use para implementar rotas web, links diretos, histórico e restauração de foco."
---

# Roteamento e navegação web

## Parte 1 — Leitura e planejamento

Inventarie rotas públicas e protegidas, URLs antigas, parâmetros e acesso direto. Defina histórico, rolagem e foco para navegação nova e para voltar e avançar. Em modo somente leitura, entregue a matriz de rotas e redirecionamentos.

## Parte 2 — Implementação e validação

1. Reutilize links e redirecionamentos do roteador. Valide parâmetros, destinos de retorno e permissões no servidor quando aplicável. Mantenha o retorno do login restrito a destinos internos e evite ciclos. Preserve o estado compartilhável na URL e trate páginas ausentes e indisponíveis.
2. Atualize o título e gerencie foco após mudanças relevantes de rota. Restaure rolagem e foco ao voltar ou avançar quando viável, respeitando âncoras. Trate navegação interrompida e edições pendentes pelos mecanismos do roteador.
3. Teste acesso direto, recarga, histórico, sessão expirada, destinos inválidos e registros ausentes. Entregue o contrato de rotas, as mudanças e as evidências no navegador.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Abra o link direto de uma fatura sem sessão, faça login e confirme o retorno à fatura autorizada e o comportamento do botão Voltar.

## Skill relacionada

- [web-end-to-end-testing](../web-end-to-end-testing/SKILL.md)

Em instalação parcial, use verificações equivalentes e registre as pendências.
