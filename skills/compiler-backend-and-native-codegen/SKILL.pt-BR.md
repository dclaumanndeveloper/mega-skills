---
name: compiler-backend-and-native-codegen
description: "Use when building an ahead-of-time compiler backend for native code generation, instruction selection, register allocation and ABI correctness. Use para gerar código nativo a partir de uma representação intermediária, selecionar instruções, alocar registradores e fazer compilação cruzada."
---

# Backend de compiladores e geração de código nativo

## Parte 1 — Análise e planejamento

1. Identifique a representação intermediária (IR), a semântica numérica, os erros observáveis e o interpretador de referência. Rejeite operações incompatíveis antes de criar artefatos.
2. Escolha a plataforma de destino, o formato de objeto, o montador, o linker e a raiz das bibliotecas de destino. Compare registradores de argumentos, registradores preservados e alinhamento em x86-64 System V, AArch64 AAPCS64 e RV64 psABI.
3. Mapeie operações da IR para instruções ou um backend mantido. Defina larguras dos operandos, tratamento de estouros, convenção de chamada, realocação e posições de depuração.
4. Estime a demanda por registradores a partir dos intervalos de vida dos valores. Planeje espaços temporários na pilha, prólogo, epílogo e alinhamento. Registre versões das ferramentas e alvos nativos ou emulados disponíveis.

Em **modo somente leitura**, grave apenas relatórios. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e testes

1. Valide a IR e traduza cada operação para variáveis temporárias tipadas. Preserve ordem de avaliação, falhas intermediárias e posições de origem. Não interpole texto do programa em Assembly ou comandos de shell.
2. Selecione instruções e aloque registradores diretamente ou delegue às ferramentas. Inspecione o Assembly buscando movimentos desnecessários, transferências para a pilha, registradores preservados, chamadas alinhadas e retornos corretos.
3. Monte objetos, inspecione arquitetura, símbolos e realocações e faça a ligação com o runtime de destino. Separe as saídas de cada compilação e evite sobrescrever arquivos.
4. Faça compilação cruzada com compilador e bibliotecas compatíveis. Teste em dispositivo ou emulador e registre qual foi usado. Evite comparar tempos emulados com desempenho nativo.
5. Compare resultados nativos com o interpretador no domínio comum. Teste IR inválida, limites, estouros intermediários e chamadas pela ABI. Meça níveis de otimização separadamente da inicialização do processo.

## Referência executável

Mantenha a skill do compilador ao lado desta. Em `scripts/` no Linux com Python 3.10+ e GCC, rode `python3 -B native.py '2+3*x' build` e depois `./build/program 4`. O resultado esperado é 14. Use um diretório novo por compilação.
O adaptador traduz instruções de pilha para variáveis temporárias em C com verificação de estouro. O GCC seleciona instruções e gerencia registradores e pilha. Gera compute.c, compute.s, compute.o e program. O executável requer o runtime C de destino. Recebe um inteiro x de 64 bits com sinal e retorna código 1 para entrada inválida ou 2 para estouro aritmético.
Rode `python3 -B test_native.py` e `python3 -B benchmark.py`. Para ARM64, acrescente `--cc aarch64-linux-gnu-gcc` à compilação e rode `qemu-aarch64 -L /usr/aarch64-linux-gnu build/program 4` com os pacotes correspondentes. Use os equivalentes riscv64 para RV64.

## Entrega

Entregue backend, matriz de destinos, contrato de ABI, instruções de compilação reproduzíveis, testes de equivalência, medições e limites. Em revisão ou auditoria completa, gere relatórios técnicos em `.md` e `.pdf` seguindo project-review-router. Em instalação parcial, instale a skill do compilador ou adapte lower à IR local. Renderize o Markdown em PDF com resumo, evidências, severidade, ações e limites.

### Exemplo

Compile `(x+1)-1` com otimização ativa. Confirme que o executável devolve x para 4 e informa estouro para o maior inteiro de 64 bits com sinal.

## Skills relacionadas

- [compiler-and-transpiler-development](../compiler-and-transpiler-development/SKILL.md)
- [compiler-optimization-and-ir-development](../compiler-optimization-and-ir-development/SKILL.md)
- [assembler-and-linker-development](../assembler-and-linker-development/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
