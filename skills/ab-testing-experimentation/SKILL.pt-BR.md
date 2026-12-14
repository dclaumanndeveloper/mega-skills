---
name: ab-testing-experimentation
description: Use when designing, instrumenting, running authorized A/B tests, or analyzing randomized experiments and their guardrail metrics. Use também para planejar, instrumentar, executar ou analisar testes A/B e experimentos controlados.
---

# Experimentação e testes A/B

Meça o efeito de uma mudança por comparação controlada. Use a infraestrutura de experimentação existente e [feature-flag-management](../feature-flag-management/SKILL.md) para controlar a liberação.

## 1. Planejar

- Registre hipótese, controle, variantes, população elegível, unidade de randomização, proporções e janela de atribuição. Considere interferência entre usuários ou contas e escolha grupos que preservem a independência necessária.
- Defina antes do início a métrica principal e seu denominador, efeito mínimo relevante, tamanho de amostra, duração mínima, métricas de proteção como erros e latência, e critérios de parada. Escolha análise de horizonte fixo ou método sequencial adequado para decisões intermediárias. Planeje o tratamento de múltiplas comparações quando aplicável.

## 2. Instrumentar e executar

- Implemente atribuição aleatória estável por experimento e unidade. Registre atribuição e exposição como eventos distintos, com deduplicação, versão e identificador autorizado. Registre resultados na janela acordada. Minimize dados pessoais e preserve autorização e isolamento em todas as variantes.
- Teste em ambiente isolado os dois caminhos, persistência da atribuição, ausência de eventos, duplicação e isolamento entre variantes. Verifique a disponibilidade das métricas e, se necessário, use um teste A/A para validar a instrumentação.
- Inicie em produção somente com autorização para projeto, público, porcentagem e janela. Verifique a distribuição observada contra a esperada, perda de dados e cruzamento entre variantes. Pause diante de divergências relevantes ou degradação nos limites de proteção. Registre a interrupção e desative a variante conforme autorização.

## 3. Analisar e decidir

- Confira qualidade e maturidade dos eventos antes de estimar o efeito. Faça a análise principal pela atribuição original quando esse for o desenho definido, sem excluir seletivamente usuários que não concluíram o fluxo. Analise segmentos exploratórios como hipóteses.
- Relate tamanho dos grupos, efeito absoluto e relativo, intervalo de confiança ou incerteza equivalente, qualidade da medição e resultados das métricas de proteção. Preserve a unidade de randomização na análise. Verifique importância prática e registre como inconclusivo quando a evidência for insuficiente.
- Entregue código ou configuração, verificações executadas, relatório e decisão proposta. Distinga experimentos preparados, iniciados, pausados e concluídos. Promova ou encerre o rollout conforme a autorização e registre o estado final. Em instalações parciais, se alguma skill irmã referenciada não estiver instalada localmente, aplique a verificação mínima equivalente e registre o que ficou fora de escopo ou pendente em vez de falhar.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para um novo checkout, atribua cada conta a uma variante estável e meça a proporção de contas elegíveis que concluíram o pedido na janela definida. Acompanhe erros de pagamento e latência. Se houver desequilíbrio de grupos ou falha de coleta, investigue a instrumentação antes de interpretar o resultado.

## Skills relacionadas

- [exploratory-data-analysis-and-statistics](../exploratory-data-analysis-and-statistics/SKILL.md) para a análise exploratória que gera as hipóteses a testar.
- [product-pricing-and-packaging](../product-pricing-and-packaging/SKILL.md) para testes de preço.
- [conversion-optimization-and-landing-pages](../conversion-optimization-and-landing-pages/SKILL.md) para testes em páginas e funis de conversão.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
