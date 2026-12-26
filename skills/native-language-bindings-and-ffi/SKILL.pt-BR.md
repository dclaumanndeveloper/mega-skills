---
name: native-language-bindings-and-ffi
description: "Use when exposing or consuming native libraries across language runtimes with foreign function interfaces (FFI): C ABI, Rust bindings, Python ctypes or PyO3, Node-API addons, .NET P/Invoke, calling conventions, memory ownership, error translation and native binary compatibility. Use para expor ou consumir bibliotecas nativas entre linguagens com FFI: ABI C, bindings Rust, Python ctypes ou PyO3, addons Node-API, .NET P/Invoke, convenções de chamada, propriedade de memória, tradução de erros e compatibilidade binária."
---

# Bindings de linguagens nativas e FFI

Use esta skill para uma fronteira nativa dentro do mesmo processo entre linguagens. Para desenvolvimento de crates Rust use [rust-development-and-cargo](../rust-development-and-cargo/SKILL.md); para Wasm use [webassembly-development-and-integration](../webassembly-development-and-integration/SKILL.md). Para IPC desktop ou plugins de framework, use as skills correspondentes: um contrato de IPC ou plugin não constitui por si só uma ABI nativa.

## Parte 1 — Leitura e planejamento

1. Identifique produtor, runtimes consumidores, SOs/arquiteturas suportados, toolchains, convenção de chamada, versão da ABI, modo de linkedição e artefato de distribuição. Reproduza a partir do binário construído no consumidor real. Separe falhas de compilação, linker, carregamento, símbolo ausente, arquitetura incompatível e execução.
2. Escolha a integração mais restrita. Use ABI C para chamadas simples entre linguagens; Python ctypes/cffi para interface C existente ou PyO3 para objetos nativos de Python; Node-API para addon nativo do Node; .NET P/Invoke para interface C com marshalling explícito. Prefira IPC se código nativo não confiável ou sujeito a travamentos exigir isolamento de processo. Confira os requisitos oficiais de ABI e toolchain de cada runtime sem presumir que compatibilidade de código-fonte implica compatibilidade binária.
3. Escreva o contrato da fronteira antes de implementar: tipos de largura fixa, layout/alinhamento, codificação, comprimentos, nulabilidade, propriedade, lifetimes válidos, alocador, afinidade de threads, callbacks e códigos de falha. Não exponha diretamente layouts específicos do Rust, STL do C++ ou objetos gerenciados por outra linguagem via ABI C. Use handles opacos ou buffers do chamador; defina a liberação na própria biblioteca que aloca.
4. Identifique as restrições de cada runtime: vínculo com interpretador Python e comportamento GIL/free-threaded, ciclo de vida do ambiente e workers Node, pinning e vida dos delegates .NET, e encerramento com callbacks em andamento. Decida se o trabalho pode bloquear o event loop do host ou exige worker explícito.

Em **modo somente leitura**, preserve código, builds e publicação; reporte severidade, origem, evidência, aplicabilidade/estado e ação recomendada.

## Parte 2 — Implementação e validação

1. Exporte símbolos deliberados e versionados com convenção de chamada explícita e cabeçalhos ou declarações documentados. Valide a versão da ABI antes de chamar símbolos incompatíveis. Use layouts compatíveis com C quando necessário e compare tamanho, alinhamento e larguras inteiras no consumidor real. Não presuma equivalência entre long ou bool do C em diferentes plataformas e os tipos da linguagem.
2. Restrinja operações unsafe. Valide comprimentos e limites numéricos antes de converter; conferir null não comprova validade de ponteiro não nulo. Defina quem possui e libera cada alocação, evite cruzar alocadores, mantenha empréstimos válidos somente pelo período combinado e impeça double free e use-after-free. Mantenha callbacks registrados até terminar o trabalho nativo; não chame o host em threads arbitrárias sem mecanismo suportado pelo runtime.
3. Traduza erros nativos em códigos estáveis e exceções/resultados do host. Impeça panics ou exceções de atravessarem ABI incompatível (capture e traduza quando suportado ou documente abort). Preserve a saída em falhas se prometido. Não trunque silenciosamente inteiros do host, retorne referências a armazenamento temporário nem permita que handles opacos ultrapassem seu lifetime válido.
4. Construa e inspecione nomes exportados, arquitetura, dependências binárias e caminhos do loader. Carregue artefato conhecido e confiável em vez de depender do diretório atual ou busca ambiente. Para pacotes, documente plataforma/arquitetura, ABI do runtime, libc ou SO mínimo e bibliotecas dependentes. Teste wheels, addons ou pacotes instalados em consumidores limpos quando distribuir; use [python-packaging-and-pyproject](../python-packaging-and-pyproject/SKILL.md) e [release-versioning-and-publishing](../release-versioning-and-publishing/SKILL.md) conforme aplicável.
5. Rode testes da biblioteca e chamadas reais do host sobre o mesmo build. Cubra limites, Unicode/NUL embutido quando relevante, tradução de erros, binários ausentes ou incompatíveis, chamadas repetidas, lifetime e encerramento; valide entradas negativas seguras sem dereferenciar ponteiros inválidos fabricados. Adicione sanitizers ou testes de vazamento quando suportados. Teste a ABI anterior com a biblioteca nova se prometer retrocompatibilidade.
6. Execute combinações suportadas de SO/arquitetura/runtime nativamente; compilação cruzada não prova compatibilidade em execução. Registre combinações não suportadas e diferencie falhas simuladas de testes nativos executados. Não publique sem autorização.

## Referência executável

Na pasta scripts desta skill, com Rust 1.85.0 e Python 3.12, rode `cargo +1.85.0 build --locked --offline` e `python -B test_binding.py` (use python3 se necessário). O cdylib Rust sem dependências externas expõe ABI versão 1 e adição i64 verificada com ponteiro de saída pertencente ao chamador. Python ctypes declara assinaturas exatas, valida intervalos e traduz status de overflow em exceção. A suíte carrega o binário real, exercita entradas válidas e inválidas, ponteiro de saída nulo e saída preservada no overflow, além de incompatibilidade de ABI simulada. O cabeçalho C tem consumidor de fumaça no Linux: `cc -std=c11 -Wall -Wextra -Werror test_header.c -Ltarget/debug -lchecked_ffi -o target/test_header`, depois `LD_LIBRARY_PATH=target/debug target/test_header`. O CI roda o consumidor Python em Linux e Windows. O exemplo não comprova PyO3, Node-API, P/Invoke, callbacks, alocação nativa ou compatibilidade de wheels.

## Entrega

Entregue o contrato API/ABI, regras de propriedade e falha, comandos de build e carregamento, resultados de consumidores nativos, matriz suportada, limites de migração e distribuição. Em revisão ou auditoria completa, entregue `.md` e `.pdf` seguindo [project-review-router](../project-review-router/SKILL.md). Confira os dois arquivos e reporte falhas.

### Exemplo

Exponha um cálculo Rust existente ao Python sem iniciar outro processo. Compile cdylib com símbolo de versão da ABI, declare larguras exatas no cabeçalho C e ctypes e rejeite valores Python fora do intervalo antes de entrar no código nativo. Confira se overflow na adição retorna status e preserva a saída do chamador. Teste a biblioteca compilada em cada SO suportado e rejeite ABI incompatível antes de invocar o cálculo.

## Skills relacionadas

- [rust-development-and-cargo](../rust-development-and-cargo/SKILL.md)
- [python-packaging-and-pyproject](../python-packaging-and-pyproject/SKILL.md)
- [webassembly-development-and-integration](../webassembly-development-and-integration/SKILL.md)
- [desktop-and-browser-extension-development](../desktop-and-browser-extension-development/SKILL.md)
- [application-error-handling](../application-error-handling/SKILL.md)
- [release-versioning-and-publishing](../release-versioning-and-publishing/SKILL.md)

Em instalação parcial, aplique verificações mínimas equivalentes, renderize o Markdown de revisão localmente com resumo, evidências, severidade, ações e limites, e registre alvos ou ferramentas ausentes.
