---
name: conversion-optimization-and-landing-pages
description: "Use when designing, reviewing, or improving landing pages and conversion funnels: value proposition, page structure, forms, social proof, performance, measurement, and iteration. Use para projetar, revisar ou melhorar páginas de captação e funis de conversão: proposta de valor, estrutura da página, formulários, prova social, desempenho, medição e iteração."
---

# Otimização de conversão e páginas de captação

Esta skill trata de **levar visitantes a uma ação específica** (cadastro, compra, contato, download). A medição de eventos fica em [product-analytics-instrumentation](../product-analytics-instrumentation/SKILL.md), os testes controlados em [ab-testing-experimentation](../ab-testing-experimentation/SKILL.md), a descoberta em buscadores em [technical-seo-and-indexing](../technical-seo-and-indexing/SKILL.md), o desempenho da página em [frontend-performance-optimization](../frontend-performance-optimization/SKILL.md), os e-mails de nutrição em [email-marketing-campaigns](../email-marketing-campaigns/SKILL.md) e o texto em [editorial-content-production](../editorial-content-production/SKILL.md).

## Parte 1 — Leitura e planejamento

1. Defina uma única ação principal por página, quem é o público e de onde ele vem (anúncio, busca, e-mail, indicação), e o que ele espera encontrar. A mensagem da página deve continuar a promessa do canal de origem.
2. Meça o funil atual: visitas, rolagem, cliques, início e conclusão do formulário, taxa de conversão por origem e dispositivo, e onde as pessoas desistem. Veja a página no celular, com conexão lenta e com leitor de tela.
3. Liste as hipóteses a partir de dados e de conversas com clientes (o que não foi compreendido, qual objeção impede a ação), e não a partir de preferências de quem desenha a página.
4. Revise as restrições: consentimento para cookies e rastreamento, termos exigidos, marca e requisitos de acessibilidade.

Em **modo somente leitura**, entregue os achados sobre a página e o funil atuais no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar o projeto.

## Parte 2 — Implementação e validação

1. Escreva a proposta de valor logo no início: o que é, para quem, qual o benefício principal e a prova de que funciona, em linguagem do cliente. Um título claro vale mais que um slogan criativo.
2. Estruture a página para o caminho da decisão: benefício, como funciona, prova social verificável (depoimentos reais, números, logotipos autorizados), respostas às objeções mais comuns e uma chamada para ação visível e repetida, com verbo claro.
3. Reduza o atrito do formulário: peça só o que é necessário para o próximo passo, use rótulos visíveis, validação clara, preenchimento automático e mensagens de erro específicas. Explique para que servem os dados e como cancelar.
4. Garanta carregamento rápido e boa experiência no celular, imagens otimizadas e conteúdo estável, conforme [frontend-performance-optimization](../frontend-performance-optimization/SKILL.md). Evite pop-ups intrusivos e padrões enganosos (contagens falsas, urgência artificial, cancelamento escondido).
5. Instrumente os eventos do funil e a origem de cada visita, respeitando o consentimento, e teste uma mudança por vez com tamanho de amostra e duração definidos antes, conforme [ab-testing-experimentation](../ab-testing-experimentation/SKILL.md).
6. Acompanhe a qualidade, não só o volume: conversão até o resultado final (cliente ativo, venda), custo por conversão e retenção. Documente o que foi testado, o resultado e o aprendizado, e revise o funil periodicamente.

## Entrega

Entregue o diagnóstico do funil com os pontos de desistência, a página ou as mudanças propostas com hipóteses, a especificação de eventos e metas, o plano de testes e o registro dos resultados e aprendizados.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se 70% dos visitantes de uma página de inscrição desistem no formulário de oito campos, reduza para três, explique o uso dos dados, teste a nova versão contra a antiga por duas semanas e avalie também quantos inscritos ativam a conta.

## Skills relacionadas

- [ab-testing-experimentation](../ab-testing-experimentation/SKILL.md) para testar as mudanças com rigor.
- [product-analytics-instrumentation](../product-analytics-instrumentation/SKILL.md) para medir o funil.
- [email-marketing-campaigns](../email-marketing-campaigns/SKILL.md) para nutrir quem se cadastrou.
- [user-onboarding-and-activation](../user-onboarding-and-activation/SKILL.md) para a experiência logo após o cadastro.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
