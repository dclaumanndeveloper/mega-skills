---
name: webassembly-development-and-integration
description: "Use when compiling code to WebAssembly or integrating Wasm modules in browsers, servers, or edge runtimes: toolchain, JS interop, memory, performance, size, and sandbox security. Use para compilar código para WebAssembly ou integrar módulos Wasm em navegadores, servidores e edge: toolchain, interoperação com JS, memória, desempenho, tamanho e segurança."
---

# WebAssembly: desenvolvimento e integração

Esta skill trata de **módulos Wasm** (Rust, C/C++, Go, AssemblyScript e outros) e da integração com o hospedeiro. Desempenho geral do front-end fica em `../frontend-performance-optimization/SKILL.md`, profiling em `../application-profiling/SKILL.md`, isolamento de código não confiável em `../untrusted-code-execution-sandboxing/SKILL.md` e extensões de navegador em `../desktop-and-browser-extension-development/SKILL.md`.

Para desenvolvimento de workspace Rust nativo fora da fronteira Wasm, use [rust-development-and-cargo](../rust-development-and-cargo/SKILL.md).

## Parte 1 — Leitura e diagnóstico

1. Defina o motivo de usar Wasm: cálculo intenso (processamento de imagem, criptografia, parsing), reaproveitar uma biblioteca existente, portabilidade ou isolamento de plugins. Se JavaScript atende, registre e não adicione a complexidade.
2. Identifique o alvo (navegador, Node, Deno, runtime como Wasmtime ou Wasmer, edge) e a interface: WASI, o modelo de componentes ou chamadas diretas por JS. Verifique o suporte de recursos (SIMD, threads, exceções, GC) nos navegadores e runtimes declarados.
3. Revise a fronteira host-módulo: custo de copiar dados entre a memória do JS e a linear do Wasm, serialização de estruturas complexas, tipos suportados e quem libera a memória. Muitas chamadas pequenas pela fronteira costumam custar mais do que o ganho.
4. Revise tamanho e carregamento: tamanho do binário, compilação em streaming, cache, carregamento sob demanda e degradação quando Wasm não está disponível.
5. Revise a segurança: o módulo só acessa o que o hospedeiro importa; limite memória, tempo de execução e capacidades (arquivos, rede) concedidas, e trate entradas não confiáveis como em qualquer código nativo, porque falhas de memória no código original persistem dentro do módulo.

Em **modo somente leitura**, entregue o diagnóstico e o plano, no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar o build.

## Parte 2 — Implementação e validação

1. Fixe a versão da toolchain e do alvo, gere o módulo e as ligações (por exemplo, `wasm-bindgen` ou `wasm-pack` para Rust, Emscripten para C/C++) e otimize com `wasm-opt`, medindo o tamanho antes e depois.
2. Minimize a fronteira: passe buffers contíguos, agrupe chamadas e processe em lote no lado do módulo. Em navegadores, use Web Workers para não bloquear a interface.
3. Meça contra a versão em JavaScript no mesmo dado e na mesma máquina, com variação entre execuções, em mais de um navegador. Descarte o Wasm se o ganho não compensar o custo de manutenção.
4. Teste o módulo isoladamente e pela integração real, incluindo entradas inválidas, esgotamento de memória e falha de carregamento, e mantenha a política de CSP compatível (`wasm-unsafe-eval`, quando necessário) conforme `../browser-security-headers/SKILL.md`.
5. Documente a toolchain, como reconstruir o módulo e como atualizar a biblioteca de origem.

## Entrega

Entregue o motivo da escolha, a configuração de build, as medições comparativas, os testes, os limites de segurança aplicados e o que ficou sem verificar por navegador ou runtime.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para redimensionar imagens grandes no navegador, compile a rotina em Rust para Wasm, execute em um Worker, passe o buffer uma única vez e confirme com medição que o tempo cai em relação ao JavaScript sem aumentar o tamanho do pacote além do orçamento.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
