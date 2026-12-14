---
name: cross-browser-and-device-compatibility
description: "Use when defining or auditing browser and device support for a web application, including feature detection, polyfills, progressive enhancement, and compatibility testing. Use para definir ou auditar o suporte a navegadores e dispositivos de uma aplicação web: detecção de recursos, polyfills, melhoria progressiva e testes de compatibilidade."
---

# Compatibilidade entre navegadores e dispositivos

Esta skill define **quais ambientes a aplicação suporta e como degrada neles**. A execução de jornadas em navegador fica em [web-end-to-end-testing](../web-end-to-end-testing/SKILL.md), o desempenho em [frontend-performance-optimization](../frontend-performance-optimization/SKILL.md) e a acessibilidade em [accessibility-audit-and-remediation](../accessibility-audit-and-remediation/SKILL.md).

## Parte 1 — Leitura e diagnóstico

1. Levante os navegadores e dispositivos reais dos usuários pelos dados de acesso e pelos requisitos de negócio, incluindo versões antigas de sistemas móveis, navegadores embutidos em aplicativos e telas pequenas ou de alta densidade. Registre a política de suporte por nível: totalmente suportado, funcional com degradação e sem suporte.
2. Descubra o que o código assume: configuração de compilação e de alvos (como `browserslist`), recursos de CSS e JavaScript usados, APIs do navegador sem verificação de disponibilidade e dependências que exigem versões novas.
3. Compare cada recurso usado com a política de suporte em uma fonte atualizada de compatibilidade e liste as lacunas por ambiente, com o efeito percebido pelo usuário.
4. Verifique comportamentos que variam entre motores, como formulários, rolagem e viewport em dispositivos móveis, tratamento de datas, armazenamento local em modo privado, mídia com reprodução automática e permissões.

Em **modo somente leitura**, entregue a matriz de recurso por ambiente e os achados no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar o projeto.

## Parte 2 — Implementação e validação

1. Defina a política e os alvos de compilação em um único lugar versionado e faça a ferramenta de build usá-los para transpilar e prefixar apenas o necessário.
2. Use melhoria progressiva: o conteúdo e a ação principal funcionam com HTML e CSS básicos, e os recursos modernos são camadas opcionais. Detecte o recurso, não o navegador, e ofereça uma alternativa ou polyfill carregado só onde falta.
3. Corrija as lacunas por impacto: bloqueio de tarefa primeiro, depois degradação visual. Para cada recurso sem suporte, escolha entre alternativa, polyfill ou remoção, e registre a decisão.
4. Teste a matriz mínima em navegadores reais ou em serviço de dispositivos, cobrindo as jornadas críticas, o primeiro carregamento e a interação por toque. Automatize em [web-end-to-end-testing](../web-end-to-end-testing/SKILL.md) o que for estável.
5. Acrescente uma verificação no CI que falhe quando uma dependência ou recurso novo exceder a política.

## Entrega

Entregue a política de suporte, a matriz de recursos por ambiente, as correções e decisões com justificativa, os resultados dos testes por ambiente e as limitações aceitas.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se o checkout quebra em um navegador embutido de aplicativo que não suporta uma API de pagamento, detecte a ausência do recurso, ofereça o formulário tradicional como alternativa, teste nesse ambiente e registre o suporte como "funcional com degradação".

## Skills relacionadas

- [web-end-to-end-testing](../web-end-to-end-testing/SKILL.md) para automatizar as jornadas por navegador.
- [frontend-performance-optimization](../frontend-performance-optimization/SKILL.md) para o custo de polyfills e do código transpilado.
- [accessibility-audit-and-remediation](../accessibility-audit-and-remediation/SKILL.md) para verificar leitores de tela e navegação por teclado por ambiente.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
