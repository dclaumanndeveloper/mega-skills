---
name: compiler-and-transpiler-development
description: "Use when building or evolving a compiler, interpreter, DSL, or source-to-source transpiler: lexing, parsing, syntax trees, semantic lowering, code generation, diagnostic spans, source maps and differential tests. Use para criar ou corrigir compiladores, interpretadores, linguagens de domínio e transpiladores: lexer, parser, AST, transformação semântica, geração de código, diagnósticos e mapas de origem."
---

# Desenvolvimento de compiladores e transpiladores

Use este fluxo para ferramentas de linguagem que recebem um programa e emitem outro programa ou representação executável, não para configuração comum de compiladores ou diagnósticos de lint.

Para integrar análise e navegação aos editores via LSP, use [language-server-development](../language-server-development/SKILL.md).

## Parte 1 — Análise e planejamento

1. Identifique linguagem e versão de entrada, runtime ou linguagem de destino, sintaxe, tipos e recursos suportados e comportamento esperado em cada fronteira. Fixe o toolchain e escolha uma referência confiável ou especificação da linguagem, não apenas snapshots de saídas anteriores.
2. Defina gramática e contrato semântico das construções suportadas. Especifique precedência, ordem de avaliação, escopo, vinculação, efeitos colaterais, precisão numérica e comportamento excepcional. Declare recursos não suportados e limites; rejeite-os com códigos estáveis de diagnóstico em vez de mudar o significado silenciosamente.
3. Mapeie o pipeline: fonte, tokens, AST (árvore sintática abstrata), resolução de nomes e tipos, representação intermediária, redução ou otimização, emissão e execução. Reaproveite parsers consolidados quando adequado. Determine quais fases preservam posições e quando cada fase valida invariantes.
4. Estabeleça casos de diagnóstico para entradas malformadas, sintaxe não suportada, aninhamento, ocultação de nomes e precedência ambígua quando aplicáveis. Registre unidades de deslocamento, codificação, convenções de linha/coluna e requisitos de mapas de origem antes de definir a saída.

Em **modo somente leitura**, preserve fonte e configuração; grave apenas relatórios com severidade, origem, evidência, aplicabilidade/estado e ação recomendada.

## Parte 2 — Implementação e validação

1. Construa tokens e árvores com tipos explícitos de nós e intervalos na fonte. Preserve agrupamento, espaços e comentários quando prometer fidelidade de ida e volta. Limite recursão, tamanho da entrada e trabalho de recuperação. Em entrada malformada, informe o intervalo ofensivo e não emita artefato parcial salvo em modo explicitamente projetado para isso.
2. Valide vinculação e tipos antes da redução semântica. Implemente transformações pequenas com testes independentes e invariantes explícitos. Não duplique avaliações nem altere a ordem de avaliação e os efeitos colaterais; aplique otimizações somente sob suas precondições.
3. Emita construções do destino com escritores estruturados e escape corretamente literais e identificadores. Nunca injete fonte não validada como instrução gerada nem execute fonte não confiável com avaliação dinâmica. Para saída executável, teste em runtime isolado com as capacidades estritamente necessárias.
4. Mapeie intervalos gerados aos intervalos originais em cada transformação. Teste mapas aninhados, escapes, textos multilinha, regiões somente geradas e a convenção de deslocamento do consumidor. Diferencie um mapa simples interno de intervalos de um formato padronizado de source map.
5. Reanalise ou verifique a saída e execute-a no destino real. Compare resultados observáveis, diagnósticos, ordem de avaliação e efeitos com referência independente ou baseline usando as mesmas entradas. Inclua casos gerados baseados em propriedades e regressões; confira que a sintaxe não suportada não é aceita silenciosamente.
6. Teste determinismo da saída, erros de compilação, orçamento de memória e tempo e destinos relevantes. Em upgrades, compare contratos antigos e novos e documente diferenças deliberadas. Exija evidência de artefato e runtime reais antes de prometer compatibilidade.

## Referência executável

Na raiz do catálogo, rode `python3 -B skills/compiler-and-transpiler-development/scripts/test_compiler.py`. A referência Python sem dependências analisa uma linguagem pequena de expressões inteiras, resolve nomes externos, reduz para instruções de pilha e as executa com interpretador limitado. Emite um intervalo por instrução e gera diagnósticos para entradas inválidas. Os testes comparam expressões suportadas com um percurso independente da AST Python (sem avaliação dinâmica). Não é um parser Python geral, compilador otimizador, gerador de source maps padronizado nem sandbox de produção.

## Entrega

Entregue gramática, escopo e semântica, pipeline de compilação, contratos de diagnóstico e mapeamento, testes reproduzíveis, evidências de compatibilidade e limites conhecidos. Para revisão ou auditoria completa, entregue relatórios em `.md` e `.pdf` mesmo em modo somente leitura. Use project-review-router quando disponível ou renderize o Markdown localmente com resumo, evidências, severidade, ações e limites. Verifique os arquivos e informe falhas.

### Exemplo

Transforme uma linguagem pequena de expressões com inteiros, variáveis, parênteses, menos unário, soma, subtração e multiplicação em instruções de pilha. Para `2 + 3 * x` com `x = 4`, confirme que o programa emitido retorna 14; verifique então que as instruções de multiplicação e soma apontam aos respectivos operadores originais. Rejeite variável desconhecida no intervalo de origem. Compare programas gerados com interpretador independente de expressões e informe divergências como regressões.

## Skills relacionadas

- [custom-linter-and-static-analysis](../custom-linter-and-static-analysis/SKILL.md) para regras de diagnóstico e correções seguras, não compilação de linguagens.
- [javascript-framework-creation](../javascript-framework-creation/SKILL.md) para runtime, ciclo de vida e distribuição de frameworks.
- [webassembly-development-and-integration](../webassembly-development-and-integration/SKILL.md) para compilação Wasm com toolchains existentes e integração do resultado.
- [differential-testing-and-migration-validation](../differential-testing-and-migration-validation/SKILL.md) para equivalência com baseline.
- [property-based-testing](../property-based-testing/SKILL.md) para casos gerados.

Em uma instalação parcial, aplique as verificações mínimas equivalentes e registre pendências.
- [repl-and-interactive-console-development](../repl-and-interactive-console-development/SKILL.md)
- [virtual-machine-and-bytecode-development](../virtual-machine-and-bytecode-development/SKILL.md)
- [type-system-and-inference-development](../type-system-and-inference-development/SKILL.md)
- [compiler-optimization-and-ir-development](../compiler-optimization-and-ir-development/SKILL.md)
- [compiler-backend-and-native-codegen](../compiler-backend-and-native-codegen/SKILL.md)
- [incremental-compilation-and-cache](../incremental-compilation-and-cache/SKILL.md)
