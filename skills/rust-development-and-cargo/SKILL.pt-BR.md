---
name: rust-development-and-cargo
description: "Use when building, reviewing or fixing Rust libraries and native programs: Cargo crates and workspaces, ownership, borrowing, lifetimes, structured errors, async Rust, unsafe code, cross-platform compilation, features, and testing. Use para desenvolver, revisar ou corrigir bibliotecas e programas Rust nativos: crates e workspaces Cargo, ownership, empréstimos, lifetimes, erros, Rust assíncrono, código unsafe, compilação multiplataforma, features e testes."
---

# Desenvolvimento Rust e Cargo

Use esta skill para a linguagem Rust, crates nativos e projetos com Cargo. Para compilar em Wasm e integrar com o host, use [webassembly-development-and-integration](../webassembly-development-and-integration/SKILL.md). Para UI, IPC e instaladores de Tauri ou Electron, use [desktop-and-browser-extension-development](../desktop-and-browser-extension-development/SKILL.md). Para pools de processos e orquestração geral de cargas, use [parallel-processing-and-worker-pools](../parallel-processing-and-worker-pools/SKILL.md).

## Parte 1 — Análise e planejamento

1. Identifique a raiz do workspace, crates membros, alvos (biblioteca, CLI, serviço ou bindings nativos), resolvedor do Cargo, edição, rust-version (MSRV), configuração rust-toolchain, política do Cargo.lock e plataformas suportadas. Inspecione cargo metadata e o grafo de features das dependências. Diferencie o compilador usado no CI do compilador mínimo suportado; confira ambos com o grafo de dependências declarado.
2. Reproduza o comando com falha ou teste inicial na toolchain declarada. Use resolução bloqueada quando o projeto versiona o lockfile; não o apague nem atualize dependências como solução improvisada. Separe erros do compilador, falhas de linker, problemas no build.rs ou bibliotecas nativas e falhas reais de testes. Em revisão, preserve os arquivos e registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.
3. Mapeie propriedade e tempo de vida dos dados em cada interface: prefira parâmetros emprestados quando o chamador mantém ownership, valores próprios quando dados escapam do chamador e propriedade compartilhada somente quando necessária. Identifique cancelamento e comportamento de drop nas fronteiras assíncronas, propriedade das threads e pontos onde serialização ou FFI mudam a responsabilidade por recursos.
4. Defina contratos de falha: erros de entrada, de I/O, falhas passíveis de repetição, violações de invariantes e comportamento de panic. Especifique o tratamento de overflow e codificação. Identifique features opcionais e dependências nativas do alvo antes de declarar suporte.

## Parte 2 — Implementação e validação

1. Resolva erros do compilador ajustando lifetimes, movendo ownership deliberadamente ou limitando o escopo dos empréstimos. Evite clone generalizado, lifetimes static desnecessários e Arc/Mutex introduzidos só para silenciar o compilador. Use enums e newtypes para representar estados válidos. Não exponha detalhes internos ou lifetimes desnecessários na API pública.
2. Retorne Result com erros tipados nas fronteiras falíveis da biblioteca; implemente Display e Error, preserve os erros de origem quando aplicável, use aritmética verificada em limites críticos e converta erros em códigos de saída ou respostas úteis na aplicação. Não use unwrap para entradas externas nem oculte o erro original. Teste caminhos negativos esperados sem depender de panic.
3. Em Rust assíncrono, confirme runtime, mecanismo de cancelamento, requisitos Send/Sync e fronteiras de trabalho bloqueante. Não mantenha um mutex bloqueante durante await. Acompanhe tarefas iniciadas, propague prazos, limite filas e defina o destino de efeitos parciais quando futures são descartados. Teste cancelamento durante execução e encerramento; timeout sozinho não garante interrupção de tarefas iniciadas ou bloqueantes.
4. Prefira APIs seguras. Se unsafe for indispensável, documente o contrato de segurança, validade e alinhamento de ponteiros, inicialização, propriedade, aliasing, threads e regras de panic/unwind na fronteira. Mantenha o trecho unsafe restrito e imponha os requisitos no wrapper seguro. Revise dependências unsafe e scripts de build; use Miri ou sanitizers somente quando alvos e ferramentas os suportarem, sem tratar sucesso como prova de soundness.
5. Mantenha features aditivas quando possível, dependências opcionais realmente opcionais e features padrão intencionais. Confira combinações suportadas separadamente em vez de presumir que all-features representa todos os consumidores. Revise Cargo.lock, MSRV e alterações de API pública em conjunto. Para distribuição fora do workspace use [release-versioning-and-publishing](../release-versioning-and-publishing/SKILL.md); valide o pacote sem publicar, salvo autorização.
6. Execute formatação, Clippy, build, testes e o executável real ou integração consumidora. Para lockfile versionado, comece com `cargo fmt --all -- --check`, `cargo clippy --workspace --all-targets --locked -- -D warnings` e `cargo test --workspace --locked`. Adicione matrizes de features e alvos declarados. Valide na toolchain mínima e na toolchain atual suportada; execute comportamentos específicos de SO em jobs nativos Linux e Windows, não apenas compilação cruzada. Registre versões, flags, alvos, testes e verificações não executadas.

## Referência executável

Na pasta scripts desta skill, um workspace Cargo sem dependências externas com Rust 1.85 mínimo contém a biblioteca checked-sum e uma CLI. Execute `cargo fmt --all -- --check`, `cargo clippy --workspace --all-targets --locked -- -D warnings` e `cargo test --workspace --locked`. Execute `cargo run --locked -p checked-sum-cli -- 2 -3 10` e confira 9 em stdout. Inteiro inválido, ausência de argumentos ou overflow resulta em código de saída 2 e nenhum resultado parcial em stdout. Os testes cobrem limites com sinal, overflow a cada adição e argumentos fora de Unicode no Unix. Nada é publicado. O exemplo não cobre comportamento assíncrono, FFI ou GUI.

## Entrega

Entregue código, comandos Cargo reproduzíveis, matriz de toolchains e features, resultados de testes, avisos remanescentes e limites; diferencie testes reais de execução de uma compilação aprovada. Em revisão ou auditoria completa, gere os relatórios `.md` e `.pdf` seguindo project-review-router; em instalação parcial, renderize o Markdown localmente com resumo, evidências, severidade, ações e limites. Confira ambas as saídas e identifique falhas.

### Exemplo

Uma CLI Rust recebe vários argumentos inteiros de 64 bits com sinal. Mantenha parsing e adição verificada numa biblioteca reutilizável que retorna erros estruturados; deixe a conversão dos argumentos do SO, stderr e códigos de saída para o binário. Exercite o binário compilado com entradas válidas e inválidas, teste overflow na biblioteca e valide o mesmo workspace bloqueado na toolchain mínima declarada e em Linux e Windows. Não chame um binário compilado para Windows de teste de execução no Windows.

## Skills relacionadas

- [native-language-bindings-and-ffi](../native-language-bindings-and-ffi/SKILL.md) para fronteiras de ABI nativa entre linguagens.

- [application-error-handling](../application-error-handling/SKILL.md)
- [concurrency-and-race-condition-diagnosis](../concurrency-and-race-condition-diagnosis/SKILL.md)
- [reproducible-development-environments](../reproducible-development-environments/SKILL.md)
- [release-versioning-and-publishing](../release-versioning-and-publishing/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre pendências.
