---
name: assembler-and-linker-development
description: "Use when building an assembler and static linker for a custom instruction set, with labels, relocations and symbol resolution. Use para criar montadores Assembly e linkers com símbolos, rótulos, importações, exportações e geração de bytecode."
---

# Desenvolvimento de montadores e linkers

## Parte 1 — Análise e planejamento

1. Identifique o conjunto de instruções, o codificador e o verificador existentes, a convenção de chamadas, o ponto de entrada e o formato executável. Diferencie índices de instrução de posições em bytes.
2. Especifique mnemônicos, limites de operandos, comentários, rótulos, diretivas, distinção de maiúsculas e localização de erros. Reúna programas válidos e módulos com erros intencionais.
3. Defina símbolos locais e exportados, importações explícitas, ordem dos módulos e tipos de relocação. Decida se os objetos relocáveis precisam de formato persistente versionado.
4. Limite módulos, símbolos, instruções e tamanho da saída. Defina o tratamento de duplicidades, estouros, referências pendentes e avanço acidental para outro módulo.

Em **modo somente leitura**, grave apenas relatórios. Não execute programas recebidos. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e testes

1. Analise cada módulo e registre a origem das instruções, as posições locais dos rótulos e os operandos simbólicos. Confira quantidade de operandos, literais e declarações antes de calcular endereços.
2. Atribua bases aos módulos em ordem determinística. Publique apenas exportações declaradas. Resolva cada importação uma vez e rejeite definições ausentes ou conflitantes.
3. Aplique relocações conforme as unidades e o sinal do destino. Verifique estouros antes de codificar. Mantenha um mapa de instruções para linhas de origem para os diagnósticos do verificador.
4. Valide o binário completo antes de gravar ou executar. Exija opção explícita para execução e isole externamente programas não confiáveis.
5. Compare a desmontagem e os resultados com os valores esperados. Teste referências futuras, chamadas entre módulos, nomes privados, duplicidades, importações ausentes, pilhas inválidas, determinismo e proteção contra sobrescrita.

## Referência executável

Instale a skill da VM ao lado desta. Em `scripts/` com Python 3.10+, rode `python3 -B test_assembler.py` e `python3 -B assembler.py main.asm math.asm -o demo.msv --run`. Omita as opções de saída e execução para ver a desmontagem.
A primeira instrução é o ponto de entrada. Use uma instrução em maiúsculas, um rótulo terminado em dois-pontos, .import ou .export por linha. Os símbolos distinguem maiúsculas. Ponto e vírgula inicia comentário. PUSH aceita inteiros decimais. CALL, JZ e JMP exigem símbolos.
O exemplo liga módulos em memória e gera MSV1 com índices absolutos e limite de 1.024 instruções. Não gera binários nativos nem faz ligação dinâmica.

## Entrega

Entregue gramática, regras dos símbolos, montador, linker, módulos de exemplo, comandos e resultados dos testes. Em revisão ou auditoria completa, gere relatórios técnicos em `.md` e `.pdf` seguindo project-review-router. Em instalação parcial, instale a skill da VM ou adapte o codificador e o verificador ao projeto. Renderize o Markdown em PDF com resumo, evidências, severidade, ações e limites.

### Exemplo

Ligue main.asm antes de math.asm. Confirme que CALL aponta para a instrução 6 e a execução retorna 42. Remova a exportação de twice e confira o erro de importação na linha 2 de main.asm.

## Skills relacionadas

- [virtual-machine-and-bytecode-development](../virtual-machine-and-bytecode-development/SKILL.md)
- [compiler-and-transpiler-development](../compiler-and-transpiler-development/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
