---
name: type-system-and-inference-development
description: "Use when designing type systems, static type checkers, generic constraints and type inference for custom languages. Use para criar sistemas de tipos, verificadores estáticos, inferência de tipos e unificação para linguagens próprias."
---

# Sistemas de tipos e inferência

## Parte 1 — Análise e planejamento

1. Examine a especificação da linguagem, o parser, a árvore sintática (AST), a tabela de símbolos, o runtime e as instruções de destino. Identifique verificações obrigatórias antes da geração de código.
2. Escolha tipagem estática, dinâmica ou gradual. Especifique tipos primitivos e compostos, igualdade, subtipagem, conversões, nulabilidade e validações nas fronteiras dinâmicas.
3. Defina escopos, variáveis de tipo, quantidade de parâmetros genéricos, instanciação, generalização e restrições. Diferencie nomes desconhecidos de nomes declarados sem anotação.
4. Reúna programas aceitos e rejeitados com tipos esperados e posições dos erros. Limite aninhamento, quantidade de restrições e tempo de análise.

Em **modo somente leitura**, grave apenas relatórios. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e testes

1. Resolva nomes antes da inferência. Gere restrições a partir de expressões, operadores e assinaturas de funções. Preserve posições de origem dos dois lados de cada restrição.
2. Crie variáveis de tipo novas por chamada genérica. Resolva substituições, confira o número de argumentos dos construtores e rejeite tipos infinitos por teste de ocorrência. Descarte o estado de resolução após falhas.
3. Valide os tipos inferidos contra as capacidades do destino antes de gerar instruções. Mantenha validações de execução nas entradas externas. Evite conversões silenciosas entre operandos incompatíveis.
4. Publique diagnósticos LSP por versão, usando a codificação de posições negociada. Informe tipos esperado e recebido, sugira correções válidas e limpe erros antigos após edições.
5. Teste casos positivos e negativos, independência entre chamadas genéricas, restrições recursivas, posições Unicode e rejeição antes da emissão. Rode as regressões do compilador e do runtime.

## Referência executável

Mantenha a skill do compilador ao lado desta. Em `scripts/`, rode `python3 -B test_checker.py` e `python3 -B checker.py` com Python 3.10+.
Declare nomes externos com INT, BOOL ou None para inferência. Use analyze para consultar o tipo e o ambiente inferidos. Use compile_checked para gerar instruções inteiras. O exemplo acrescenta a função genérica id(expr) e oferece tipos compostos e assinaturas pela API Python.
Use publish com a função de notificação de um servidor LSP em UTF-16 e a versão atual do documento. O exemplo não inclui transporte para o editor, subtipagem ou runtime gradual. A entrada original do compilador continua disponível separadamente.

## Entrega

Entregue regras de tipagem, verificador, diagnósticos, evidências dos testes e casos sem suporte. Em revisão ou auditoria completa, gere relatórios técnicos em `.md` e `.pdf` seguindo project-review-router. Em instalação parcial, instale a skill do compilador ou adapte a AST e a interface de geração de instruções. Renderize o Markdown em PDF com resumo, evidências, severidade, ações e limites.

### Exemplo

Infira Int para x em `id(x) * 6`. Execute com x igual a 7 e confirme 42. Declare x como Bool e verifique se o diagnóstico aponta para x antes de emitir instruções.

## Skills relacionadas

- [compiler-and-transpiler-development](../compiler-and-transpiler-development/SKILL.md)
- [language-server-development](../language-server-development/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
