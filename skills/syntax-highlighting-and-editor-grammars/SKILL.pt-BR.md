---
name: syntax-highlighting-and-editor-grammars
description: "Use when building TextMate grammars, Tree-sitter parsers and editor queries for syntax highlighting, folding and indentation. Use para criar gramáticas de editor, realce de sintaxe, indentação e dobramento de código com TextMate e Tree-sitter."
---

# Realce de sintaxe e gramáticas para editores

## Parte 1 — Análise e planejamento

1. Identifique versão da linguagem, extensões, licenças de gramáticas existentes, versões dos editores e arquivos representativos, incluindo edições incompletas.
2. Mapeie palavras-chave, operadores, identificadores, strings, escapes e comentários para escopos padrão do TextMate e capturas do Tree-sitter. Reserve tipos e referências resolvidos para tokens semânticos do servidor de linguagem.
3. Liste linguagens embutidas e regras de delimitação. Defina dobramento e recuo esperados para blocos aninhados, linhas vazias e delimitadores de fechamento.
4. Estabeleça limites de latência e memória para linhas longas e edições incrementais. Escolha temas claros, escuros e de alto contraste para inspeção visual.

Em **modo somente leitura**, grave apenas relatórios. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e testes

1. Defina scopeName e ordene os padrões TextMate. Trate escapes antes dos terminadores, limite a recuperação em entradas incompletas e evite repetições aninhadas ambíguas.
2. Implemente regras Tree-sitter, documente conflitos e adicione árvores esperadas ao corpus. Use nós nomeados em highlights.scm, folds.scm e indents.scm. Confira as capturas com os plugins instalados.
3. Para trechos embutidos, associe contentName a embeddedLanguages no TextMate e inclua a gramática interna. Em injections.scm capture @injection.content e defina injection.language. Teste delimitadores em strings e ausência do parser interno.
4. Registre contributes.languages, contributes.grammars e a configuração da linguagem no VS Code e Cursor. No Neovim, registre o tipo de arquivo e o parser compatível, instale consultas em queries/<linguagem>/ e ative realce, dobramento e indentação.
5. Compare escopos com e sem tokens semânticos. Teste Unicode, sintaxe inválida, edições incrementais contra análise completa e contraste dos temas. Meça latência p95 e pico de memória e rode regressões no CI.

## Referência executável

Em `scripts/` com Node 24, execute `npm ci --ignore-scripts --no-audit --no-fund` e `npm test`. Com Tree-sitter CLI 0.25.10, compilador C e shell POSIX, execute `sh test-tree.sh`.
Sprig aceita blocos, declarações let, inteiros, strings entre aspas e comentários com #. Os testes verificam escopos TextMate, medem o tempo para 10 mil linhas, comparam uma árvore sintática e exercitam as consultas. Adapte linguagens embutidas e integrações com editores ao projeto.

## Entrega

Entregue gramáticas, consultas, configurações, exemplos, medições e matriz de editores testados. Em revisão ou auditoria completa, gere relatórios técnicos em `.md` e `.pdf` seguindo project-review-router. Em instalação parcial, renderize o Markdown em PDF com resumo, evidências, severidade, ações e limites.

### Exemplo

Aplique o realce a `let label = "a # b"; # nota` nos dois mecanismos. Apenas o último # inicia um comentário. Confira se a linha seguinte recupera os escopos normais.

## Skills relacionadas

- [language-server-development](../language-server-development/SKILL.md)
- [compiler-and-transpiler-development](../compiler-and-transpiler-development/SKILL.md)
- [code-formatter-development](../code-formatter-development/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
