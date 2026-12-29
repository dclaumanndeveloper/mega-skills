---
name: compiler-optimization-and-ir-development
description: "Use when implementing compiler optimization passes, intermediate representations (IR), control flow graphs and SSA. Use para criar passes de otimização de compiladores, representação intermediária, propagação de constantes e eliminação de código morto."
---

# Otimização de compiladores e representações intermediárias

## Parte 1 — Análise e planejamento

1. Identifique compilador, destino, interpretador de referência e comportamento observável. Registre estouros, exceções, ordem de avaliação, referências à mesma memória, entrada e saída e limites de recursos.
2. Escolha uma representação intermediária (IR) tipada. Separe blocos nas entradas, destinos de saltos e instruções de término. Construa o grafo de fluxo de controle (CFG) com saídas excepcionais e retornos de chamadas.
3. Para atribuição única estática (SSA), calcule dominância, insira nós phi nas junções com valores vivos e renomeie definições. Rastreie posições de origem, usos e efeitos.
4. Defina pré-condições, análises preservadas ou invalidadas e custo de cada passe. Mantenha uma execução sem otimização e cargas representativas.

Em **modo somente leitura**, grave apenas relatórios. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e testes

1. Verifique tipos, dominância, entradas phi e finais de bloco antes e depois das mudanças. Recalcule análises invalidadas. Limite iterações e crescimento do código.
2. Propague constantes pelos caminhos executáveis. Calcule resultados com a aritmética do destino. Simplifique desvios, ajuste entradas phi e remova blocos inalcançáveis.
3. Reutilize expressões puras dominantes com operandos e estado de memória equivalentes. Antes de remover definições sem uso, preserve dependências de resultados, efeitos e possíveis falhas.
4. Mova invariantes para fora de laços apenas quando for seguro mesmo com zero iterações. Limite o desenrolamento de laços e a expansão de funções, renomeie variáveis locais e preserve a semântica das chamadas. Mantenha o original se faltar comprovação ou recursos.
5. Compare resultados, erros e efeitos antes e depois. Teste programas gerados, junções, laços, chamadas, estouros, não terminação e idempotência. Separe tempo de otimização, tempo de execução e número de instruções.

## Referência executável

Instale as skills do compilador e da VM MSV1 ao lado desta. Em `scripts/` com Python 3.10+, rode `python3 -B optimizer.py`, `python3 -B test_optimizer.py` e `python3 -B benchmark.py`.
A MSV1 resolve valores externos antes da otimização. O exemplo cria arestas entre instruções e definições de atribuição única em um caminho conhecido. Reutiliza expressões puras e acompanha chamadas e laços por até 128 passos. Só substitui programas maiores por resultados comprovados e codificáveis.
A especialização é limitada e não implementa junções SSA gerais. Preserva resultados inteiros e erros da VM, excluindo rastros de instruções. O benchmark inclui a validação por execução e apresenta medianas de cinco lotes de 500.

## Entrega

Entregue contrato da IR, ordem dos passes, invariantes, testes diferenciais, medições e limites. Em revisão ou auditoria completa, gere relatórios técnicos em `.md` e `.pdf` seguindo project-review-router. Em instalação parcial, instale as duas dependências ou adapte a IR ao verificador e interpretador do projeto. Renderize o Markdown em PDF com resumo, evidências, severidade, ações e limites.

### Exemplo

Compile `(x+2)*(x+2)` com x fixado em 5. Confira se os dois operandos reutilizam a mesma definição, o resultado continua 49 e o programa passa de oito instruções para duas.

## Skills relacionadas

- [compiler-and-transpiler-development](../compiler-and-transpiler-development/SKILL.md)
- [virtual-machine-and-bytecode-development](../virtual-machine-and-bytecode-development/SKILL.md)
- [jit-compiler-development](../jit-compiler-development/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
