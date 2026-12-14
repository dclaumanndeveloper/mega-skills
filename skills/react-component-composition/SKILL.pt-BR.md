---
name: react-component-composition
description: "Use when designing or refactoring reusable React component APIs with composition, slots, variants, or shared state. Use ao criar ou refatorar APIs de componentes React reutilizáveis."
---

# Composição de componentes React e APIs reutilizáveis

## Parte 1 — Leitura e diagnóstico

1. Leia a versão do React, o design system, os testes, as histórias de componentes e os pontos de uso. Em componentes novos, mapeie os primeiros casos reais. Em refatorações, inventarie props, valores padrão, eventos, refs, estilos e estados consumidos.
2. Identifique combinações inválidas, variantes implícitas e dependências entre estado, apresentação e contexto. Registre o contrato de foco, teclado, nomes acessíveis e comportamento controlado ou não controlado.
3. Escolha uma API compatível com os casos de uso. Considere slots para regiões substituíveis, componentes compostos para partes coordenadas e variantes explícitas para estados mutuamente exclusivos. Planeje a migração e os critérios de aceite. Para pedidos de revisão, encerre após o diagnóstico.

## Parte 2 — Implementação e testes

1. Reutilize as primitivas e convenções existentes. Para APIs novas, implemente casos reais antes de expandir opções. Para refatorações, preserve os contratos usados e migre consumidores por etapas. Documente alterações incompatíveis e prazos de descontinuação quando aplicável.
2. Use tipos e estados explícitos para representar combinações válidas. Defina quem possui o estado e como mudanças são comunicadas. Restrinja contexto aos componentes que precisam cooperar e preserve os limites de renderização do framework, inclusive servidor e cliente quando aplicável.
3. Preserve semântica, foco, teclado, eventos e referências necessárias. Ao permitir elementos substituíveis, defina como props, eventos e refs são encaminhados e valide os elementos suportados.
4. Teste pela interface pública. Cubra composição padrão e personalizada, seleção de variantes, estado controlado e não controlado quando oferecidos, interação por teclado e retorno de foco. Em refatorações, execute fluxos representativos dos consumidores existentes.
5. Entregue exemplos de uso, resultados dos testes e instruções de migração. Registre variantes e ambientes que ficaram sem validação.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Ao refatorar um componente `Card` com 14 props booleanas, use componentes compostos (`Card.Header`, `Card.Body`) e variantes explícitas, mantenha o foco e o nome acessível, migre os usos por etapas e escreva testes para os casos de uso reais, e não para todas as combinações.

## Referência e skills relacionadas

- [Vercel Agent Skills — Composition Patterns](https://github.com/vercel-labs/agent-skills/tree/main/skills/composition-patterns) para padrões de composição e estado. Esta skill acrescenta diagnóstico de consumidores existentes, migração e regressão de interações.
- [design-system-and-component-library](../design-system-and-component-library/SKILL.md) para manter a biblioteca e os padrões de interface.
- [accessibility-audit-and-remediation](../accessibility-audit-and-remediation/SKILL.md) para revisar acessibilidade.
- [frontend-state-and-data-fetching](../frontend-state-and-data-fetching/SKILL.md) para estado e busca de dados que alimentam os componentes.
- [typescript-strict-typing](../typescript-strict-typing/SKILL.md) para tipar props e APIs de componentes de forma estrita.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
