---
name: mobile-end-to-end-testing
description: "Use when designing or running mobile end-to-end tests on Android and iOS locally or in CI. Use ao criar e executar testes de ponta a ponta móveis no ambiente local ou no CI."
---

# Testes de ponta a ponta para aplicativos móveis

## Parte 1 — Leitura e planejamento

1. Leia a stack, os perfis de build, o ambiente de teste e o pipeline existente. Identifique os identificadores dos aplicativos, os sistemas suportados e as diferenças entre build local, simulador e dispositivo.
2. Escolha jornadas críticas, como login, navegação, permissões, links para o aplicativo e recuperação após perda de conexão. Defina dados fictícios, estado inicial, critérios de aceite e quais cenários exigem dispositivos físicos.
3. Escolha Maestro, Detox ou a ferramenta já usada conforme a stack, a interação a verificar e os runners disponíveis. Defina a matriz Android e iOS, as dependências, a disponibilidade de builds instaláveis e o orçamento de duração no CI.
4. Entregue o plano, a matriz e as lacunas. Em pedidos de auditoria, encerre após o relatório.

## Parte 2 — Implementação e testes

1. Prepare builds instaláveis e ambientes de teste isolados. Use dados determinísticos, credenciais de teste e identificadores de acessibilidade ou seletores estáveis. Controle estado do app, permissões, locale e sessão quando forem relevantes para o cenário.
2. Escreva fluxos pela interface do aplicativo com asserções de comportamento observável. Aguarde a condição esperada com prazo limitado. Cubra caminhos de sucesso e falha, incluindo abertura por link, permissões negadas e reconexão quando aplicáveis.
3. Para execução local, documente a criação ou seleção do emulador Android e simulador iOS, a instalação do build e os comandos do runner. Valide em dispositivo físico os cenários dependentes de hardware ou do comportamento real do sistema.
4. No CI, use runners compatíveis com cada plataforma, incluindo macOS com Xcode para simuladores iOS. Fixe versões de ferramentas e imagens, aguarde a inicialização dos ambientes e isole o estado de cada job. Separe instalação, execução e coleta de evidências.
5. Capture logs, relatórios e screenshots nas falhas, protegendo dados sensíveis. Registre falhas de infraestrutura separadamente. Verifique pelo menos uma jornada crítica por plataforma nos ambientes disponíveis e registre o que ficou sem validação.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para o fluxo de login e compra de um app, escreva um teste de ponta a ponta para Android e iOS, rode em emuladores no CI com dados controlados e colete capturas de tela nas falhas.

## Referência e skills relacionadas

- [Anthropic Skills — Webapp Testing](https://github.com/anthropics/skills/tree/main/skills/webapp-testing) para automação de jornadas e coleta de evidências. Esta skill adapta o fluxo a builds móveis, emuladores, simuladores e CI Android e iOS.
- [flaky-test-diagnosis-and-remediation](../flaky-test-diagnosis-and-remediation/SKILL.md) para investigar falhas intermitentes.
- [mobile-accessibility](../mobile-accessibility/SKILL.md) para testar acessibilidade com VoiceOver e TalkBack.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
