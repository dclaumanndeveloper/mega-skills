---
name: virtual-machine-and-bytecode-development
description: "Use when building a bytecode virtual machine with opcode verification, call frames, garbage collection and disassembly. Use para criar máquinas virtuais de bytecode com instruções, pilha, chamadas de função, coleta de lixo e rastreamento."
---

# Desenvolvimento de máquinas virtuais e bytecode

## Parte 1 — Análise e planejamento

1. Identifique a saída do compilador, os tipos de valores, a semântica numérica, os programas aceitos e um interpretador independente para comparação. Escolha pilha ou registradores considerando densidade de instruções e custo de execução.
2. Especifique cabeçalho, versão, ordem dos bytes, códigos de operação, tipos dos operandos, efeitos na pilha, endereçamento de saltos, convenção de chamadas e tratamento de versões incompatíveis.
3. Mapeie a vida útil dos objetos, raízes nos quadros ativos e suspensos, referências e gatilhos de coleta. Limite entrada, trabalho, profundidade de chamadas, tamanho dos inteiros, memória e volume de rastreamento.
4. Identifique limites de confiança. Isole externamente código não confiável e desative acessos implícitos ao sistema hospedeiro.

Em **modo somente leitura**, grave apenas relatórios e não execute programas recebidos. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e testes

1. Adapte a saída do compilador ao contrato do bytecode. Preserve posições de origem separadamente quando disponíveis. Crie o desmontador com o mesmo decodificador.
2. Antes da execução, valide codificação e limites. Propague alturas e tipos da pilha por desvios e chamadas. Rejeite junções inconsistentes, falta de operandos, retornos inválidos e avanço além do programa.
3. Implemente execução, saltos, quadros isolados e retornos. Desconte cada instrução do orçamento. Registre posição, operação e profundidade sem expor valores.
4. Marque todas as raízes e percorra as referências alcançáveis antes da varredura. Force coletas durante chamadas e teste ciclos em objetos ligados. Falhe de forma previsível quando objetos vivos ocuparem toda a memória disponível.
5. Compare resultados válidos com o interpretador original. Teste rejeição prévia de bytecode inválido, laços infinitos, recursão e estouro numérico. Meça cargas representativas e separe validação de execução ao investigar desempenho.

## Referência executável

Em `scripts/`, rode `python3 -B vm.py` e `python3 -B test_vm.py` com Python 3.10+. Mantenha a skill do compilador ao lado desta. O adaptador resolve LOAD como constante durante a compilação.
MSV1 usa cabeçalho de quatro bytes e, por instrução, um byte de operação e nove de operando com sinal em ordem big-endian. Saltos usam índices de instrução a partir de zero. CALL inicia uma pilha vazia e RET devolve um inteiro.
O exemplo limita o código a 1.024 instruções, a execução a 10 mil passos, as chamadas a 32, cada pilha a 64 valores, a magnitude dos inteiros a 256 bits e o heap a 128 posições. O coletor trata apenas inteiros. Os testes montam desvios e chamadas manualmente.

## Entrega

Entregue contrato de instruções, VM, verificador, desmontador, testes, medições e limites. Em revisão ou auditoria completa, gere relatórios técnicos em `.md` e `.pdf` seguindo project-review-router. Em instalação parcial, use encode e run diretamente ou instale a skill do compilador para os testes de integração. Renderize o Markdown em PDF com resumo, evidências, severidade, ações e limites.

### Exemplo

Compile `2 + 3 * x` com x igual a 4. Confirme que MUL precede ADD e que a VM retorna 14. Substitua o destino de um salto por um índice inválido e confirme que o rastreamento permanece vazio.

## Skills relacionadas

- [compiler-and-transpiler-development](../compiler-and-transpiler-development/SKILL.md)
- [untrusted-code-execution-sandboxing](../untrusted-code-execution-sandboxing/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
- [assembler-and-linker-development](../assembler-and-linker-development/SKILL.md)
- [jit-compiler-development](../jit-compiler-development/SKILL.md)
- [compiler-optimization-and-ir-development](../compiler-optimization-and-ir-development/SKILL.md)
