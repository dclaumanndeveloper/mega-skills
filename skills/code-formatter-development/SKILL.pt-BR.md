---
name: code-formatter-development
description: "Use when building a source code formatter or pretty printer with idempotent output, range formatting and comment preservation. Use para criar formatadores de código com regras de estilo, formatação ao salvar e preservação de comentários."
---

# Desenvolvimento de formatadores de código

## Parte 1 — Análise e planejamento

1. Identifique versão da linguagem, gramática, parser, construções sensíveis a espaços, arquivos gerados e exemplos representativos.
2. Confira configurações do projeto, EditorConfig e CI. Registre a precedência entre opções explícitas, regras do projeto e padrões. Resolva conflitos entre formatadores ao salvar.
3. Compare a árvore sintática concreta com a AST acompanhada dos tokens originais. Mapeie comentários, diretivas, grafia dos literais, finais de linha e regiões ignoradas aos trechos de origem.
4. Defina resultados esperados, sintaxe suportada, profundidade máxima e limites de latência para arquivos inteiros e seleções no editor.

Em **modo somente leitura**, grave apenas relatórios. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e testes

1. Analise antes de gravar. Preserve comentários e tokens significativos. Defina regras determinísticas de recuo, agrupamento e quebra de linha. Rejeite alterações inseguras e erros de sintaxe sem emitir saída parcial.
2. Expanda seleções até limites sintáticos seguros. Reutilize subárvores inalteradas na análise incremental e invalide grupos externos quando a largura mudar. Preserve os demais bytes.
3. Compartilhe o motor entre CLI e LSP. Implemente textDocument/formatting e textDocument/rangeFormatting com posições negociadas e verificação de versão. Ative um único formatador ao salvar e teste cancelamentos.
4. Compare saída esperada, estrutura sintática sem posições, ordem dos comentários e comportamento de programas de teste. Confirme que formatar duas vezes produz o mesmo resultado. Teste Unicode, escapes, CRLF, sintaxe inválida e linguagens embutidas.
5. Meça latência p95 e pico de memória em pequenas edições e arquivos grandes. Execute a verificação no CI e separe formatação em massa de alterações funcionais.

## Referência executável

Em `scripts/` com Python 3.10+, rode `python3 -B test_formatter.py`. Envie texto UTF-8 pela entrada padrão de `python3 formatter.py`. Com `--check`, os códigos 0, 1 e 2 indicam arquivo formatado, alteração necessária e erro.
Use `--config style.json` contendo `{"indent":4}` ou sobrescreva com `--indent 2` (1–8). Selecione linhas com `--lines 2 4`, contando a partir de 1 e incluindo os dois extremos.
O exemplo valida o documento inteiro. A linguagem aceita blocos nomeados, atribuições de inteiros ou strings JSON e comentários com #. Não inclui parser incremental ou servidor de editor.

## Entrega

Entregue formatador, configuração, limites de compatibilidade, evidências de testes e medições. Em revisão ou auditoria completa, gere relatórios técnicos em `.md` e `.pdf` seguindo project-review-router. Em instalação parcial, renderize o Markdown em PDF com resumo, evidências, severidade, ações e limitações.

### Exemplo

Crie um formatador para uma linguagem própria que transforme `x="a  # b"# nota` em `x = "a  # b"  # nota` e mantenha essa saída na segunda execução.

## Skills relacionadas

- [language-server-development](../language-server-development/SKILL.md)
- [custom-linter-and-static-analysis](../custom-linter-and-static-analysis/SKILL.md)
- [compiler-and-transpiler-development](../compiler-and-transpiler-development/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
- [syntax-highlighting-and-editor-grammars](../syntax-highlighting-and-editor-grammars/SKILL.md)
