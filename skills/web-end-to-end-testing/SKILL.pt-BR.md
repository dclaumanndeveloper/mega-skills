---
name: web-end-to-end-testing
description: "Use when designing, stabilizing, or running browser-based end-to-end tests for web applications locally or in CI, with tools such as Playwright or Cypress (e.g. Playwright or Cypress tests, test the whole site like a user, browser tests failing in CI). Use para projetar, estabilizar e executar testes de ponta a ponta de aplicações web no navegador, localmente ou no CI (p. ex.: testes com Playwright ou Cypress, testar o site como um usuário, testes de navegador no pipeline)."
---

# Testes de ponta a ponta para web

Esta skill trata dos testes que dirigem a **aplicação web em um navegador**. Testes móveis ficam em `../mobile-end-to-end-testing/SKILL.md`, a estratégia de regressão em `../automated-regression-testing/SKILL.md` e checagens sintéticas em produção em `../browser-monitoring/SKILL.md`.

## Parte 1 — Leitura e diagnóstico

1. Identifique a aplicação, os navegadores e dispositivos alvo, a ferramenta já adotada e as jornadas de maior valor: login, cadastro, compra, fluxos administrativos e integrações críticas. Registre quais já têm teste e a confiabilidade atual, com as falhas intermitentes e o tempo de execução no CI.
2. Defina o escopo: o teste de ponta a ponta cobre poucos fluxos críticos, e o restante fica em testes unitários, de integração e de componente. Registre o que cada teste prova e o que seria melhor verificado em camadas mais baratas.
3. Levante dependências do ambiente: dados, contas de teste, serviços externos, e-mail, pagamentos, relógio e aleatoriedade. Verifique se há ambiente isolado e dados sintéticos, e se os testes tocam serviços de terceiros ou produção.

Em **modo somente leitura**, entregue a matriz `jornada | cobertura atual | camada ideal | risco de instabilidade` e registre os achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Escreva testes por comportamento do usuário. Use seletores estáveis, como papéis acessíveis e atributos de teste dedicados, e não dependa de classes de estilo nem da estrutura do HTML. Use esperas automáticas da ferramenta em vez de pausas fixas e verifique o resultado observável, não detalhes de implementação.
2. Isole o estado: crie os dados de cada teste por API ou fixture, com contas e identificadores únicos, e limpe ao final. Autentique uma vez e reutilize o estado de sessão quando o login não for o objeto do teste. Torne os testes independentes e executáveis em paralelo.
3. Simule o que for externo ou instável, como pagamentos, e-mails e relógio, usando `../integration-test-dependencies/SKILL.md`, e mantenha poucos testes contra integrações reais em ambiente de homologação. Nunca execute fluxos destrutivos nem use credenciais reais em produção.
4. Execute no CI com navegadores fixados, paralelismo controlado, nova tentativa limitada e artefatos de diagnóstico (vídeo, traço e capturas) retidos só em falhas e sem dados sensíveis. Quando um teste falhar de forma intermitente, investigue a causa com `../flaky-test-diagnosis-and-remediation/SKILL.md` em vez de apenas repetir.
5. Valide a utilidade da suíte: introduza uma regressão conhecida e confirme que o teste falha pelo motivo certo, execute-a várias vezes e meça a taxa de instabilidade e o tempo total. Acompanhe a cobertura dos fluxos críticos e incorpore verificações de acessibilidade com `../accessibility-audit-and-remediation/SKILL.md` quando fizer sentido.

## Entrega

Entregue a suíte, a configuração do CI, a política de dados e de isolamento, a taxa de instabilidade medida e o tempo de execução. Registre navegadores, jornadas e integrações ainda sem cobertura.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para o fluxo de compra, crie o produto e a conta por API, simule o provedor de pagamento, faça o teste pela interface com seletores por papel e confirme o pedido concluído. Rode a suíte dez vezes no CI antes de torná-la obrigatória.

## Skills relacionadas

- [cross-browser-and-device-compatibility](../cross-browser-and-device-compatibility/SKILL.md) para a política e a matriz de navegadores e dispositivos.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.

[visual-regression-testing](../visual-regression-testing/SKILL.md) para comparar capturas de jornadas completas.
