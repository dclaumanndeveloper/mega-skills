---
name: language-server-development
description: "Use when building a Language Server Protocol (LSP) server for editor completion, diagnostics, navigation and refactoring. Use para desenvolver servidores de linguagem LSP com autocompletar, diagnósticos, navegação e renomeação de símbolos em editores."
---

# Desenvolvimento de servidores de linguagem

## Parte 1 — Análise e planejamento

1. Identifique linguagem, extensões, manifestos, raízes do projeto, SDK e versões dos editores.
2. Reutilize o parser e a árvore sintática (AST). Mapeie declarações, escopos, importações e referências mesmo em código incompleto.
3. Defina chaves de cache por URI e versão, dependências a invalidar e limites de memória e latência com um projeto representativo.
4. Relacione cada capacidade LSP à análise necessária e aos recursos aceitos pelo cliente. Identifique operações locais e entre arquivos.

Em **modo somente leitura**, preserve código e configurações e grave apenas relatórios. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e testes

1. Negocie capacidades em `initialize`, reserve stdout para JSON-RPC e trate cancelamento, `shutdown` e `exit`.
2. Sincronize abertura, alterações incrementais e fechamento. Respeite a codificação de posições negociada (UTF-16 por padrão), descarte resultados obsoletos e libere índices.
3. Use o mesmo resolvedor para autocompletar por escopo, documentação ao passar o mouse, definição e referências.
4. Publique diagnósticos versionados. Ofereça correções como edições revisáveis e rejeite renomeações com colisões ou vínculos ambíguos.
5. No VS Code e Cursor, configure LanguageClient com transporte stdio e seletor da linguagem. No Neovim 0.11+, use `vim.lsp.config` com cmd, filetypes e root_markers e ative com `vim.lsp.enable`. Valide cada cliente disponível.
6. Teste Unicode, CRLF, escopos aninhados e edições rápidas. Compare p95 de resposta e pico de memória em ciclos de abertura e fechamento com os limites definidos.
7. Para distribuir o servidor do projeto, configure bin e files, teste o pacote gerado por `npm pack` em instalação limpa e automatize publicação npm por tag protegida via OIDC após CI verde e autorização.

## Referência executável

Em `scripts/`, com Node.js 24 e Python 3, execute `npm ci --ignore-scripts --no-audit --no-fund` e `npm test`. Inicie com `node server.cjs --stdio`.
O exemplo privado aceita uma instrução `let nome` ou `use nome` por linha, com identificadores ASCII. Reindexa cada documento alterado isoladamente. O teste usa um cliente Python via stdio.

## Entrega

Entregue servidor, configurações, matriz de capacidades por editor e medições. Em revisão ou auditoria completa, gere relatório técnico em `.md` e `.pdf` seguindo project-review-router. Em instalação parcial, renderize o Markdown em PDF com resumo, evidências, severidade, ações e limites. Informe falhas e testes pendentes.

### Exemplo

Abra um documento com `use dog`, solicite a correção que insere `let dog` e confirme que o diagnóstico desaparece e a definição aponta para a nova linha.

## Skills relacionadas

- [compiler-and-transpiler-development](../compiler-and-transpiler-development/SKILL.md)
- [custom-linter-and-static-analysis](../custom-linter-and-static-analysis/SKILL.md)
- [release-versioning-and-publishing](../release-versioning-and-publishing/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
- [debug-adapter-development](../debug-adapter-development/SKILL.md)
- [code-formatter-development](../code-formatter-development/SKILL.md)
- [syntax-highlighting-and-editor-grammars](../syntax-highlighting-and-editor-grammars/SKILL.md)
