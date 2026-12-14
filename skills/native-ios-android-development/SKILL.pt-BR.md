---
name: native-ios-android-development
description: "Use when building or reviewing native mobile apps with Swift/SwiftUI on iOS or Kotlin/Jetpack Compose on Android: architecture, lifecycle, state, concurrency, permissions, background work, and quality. Use para construir ou revisar apps móveis nativos com Swift/SwiftUI no iOS ou Kotlin/Jetpack Compose no Android: arquitetura, ciclo de vida, estado, concorrência, permissões, trabalho em segundo plano e qualidade."
---

# Desenvolvimento móvel nativo (iOS e Android)

Esta skill trata do **código de apps nativos**. Segurança do app fica em `../mobile-app-security/SKILL.md`, testes de ponta a ponta em `../mobile-end-to-end-testing/SKILL.md`, build e distribuição em `../mobile-release-and-distribution/SKILL.md`, React Native e Expo em `../react-native-expo-performance/SKILL.md`, uso offline em `../offline-first-and-data-sync/SKILL.md` e acessibilidade em `../mobile-accessibility/SKILL.md`.

## Parte 1 — Leitura e diagnóstico

1. Identifique as plataformas e versões mínimas, a linguagem (Swift, Kotlin), o framework de interface (SwiftUI/UIKit, Jetpack Compose/Views), o gerenciador de dependências e a arquitetura em uso. Para novos projetos, confirme se um framework multiplataforma não atende melhor.
2. Revise a arquitetura: separação entre interface, estado e dados (por exemplo, MVVM ou fluxo unidirecional), injeção de dependências, módulos e testabilidade, sem lógica de negócio em telas.
3. Revise o ciclo de vida e o estado: rotação, processo morto e restauração de estado, navegação, estado de interface imutável e observável e vazamentos por referências a telas.
4. Revise concorrência e rede: Swift Concurrency e `async/await` ou coroutines e Flow, cancelamento, thread principal livre, retentativas, caches e comportamento sem conexão ou com conexão ruim.
5. Revise permissões e trabalho em segundo plano: pedir permissões no contexto, com a justificativa e o tratamento de recusa, limites do sistema para trabalho em segundo plano (BGTaskScheduler, WorkManager), notificações e consumo de bateria e dados.
6. Revise a qualidade: crashes e ANRs em ferramentas de relatório, desempenho de inicialização e rolagem, tamanho do app e conformidade com as diretrizes das lojas (Human Interface Guidelines, Material).

Em **modo somente leitura**, entregue os achados, no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar o projeto.

## Parte 2 — Implementação e validação

1. Siga as convenções oficiais da plataforma e a arquitetura do projeto, com mudanças pequenas e testáveis. Mantenha a lógica fora das telas, com estado imutável e efeitos controlados.
2. Escreva testes unitários da lógica e de interface de componentes (por exemplo, XCTest e Swift Testing, JUnit e testes de Compose) e rode em simuladores e em dispositivos reais representativos, incluindo versões antigas do sistema.
3. Meça desempenho com as ferramentas da plataforma (Instruments, Android Studio Profiler, Macrobenchmark) antes e depois, e trate crashes a partir dos relatórios de produção.
4. Valide o ciclo de vida: rotação, processo encerrado pelo sistema, interrupções, modo econômico, permissões negadas e conexão instável.
5. Documente a arquitetura, o processo de build e as decisões específicas de plataforma, e registre o que depende de dispositivo ou conta de loja indisponível.

## Entrega

Entregue as alterações, os testes, as medições, os achados por plataforma e o que não foi verificado em dispositivos ou versões específicas.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se um app Android perde o formulário ao girar a tela, mova o estado para um `ViewModel` com estado salvo, teste a rotação e a morte do processo e confirme em um dispositivo real que os dados voltam.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
