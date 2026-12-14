---
name: subscription-entitlements-and-quotas
description: "Use when designing or implementing plan-based feature access, seat limits, or usage quotas for subscription products. Use também para projetar ou implementar acesso a funcionalidades por plano, limites de assentos e cotas de uso em produtos por assinatura."
---

# Controle de acesso e cotas por plano

## Parte 1 — Leitura e planejamento

1. Leia os modelos de conta, assinatura e usuário, as regras de autorização existentes e os fluxos que criam assentos ou consomem recursos. Localize todos os pontos de entrada relevantes, incluindo API, tarefas assíncronas e operações em lote.
2. Monte uma matriz por plano com funcionalidades, limites de assentos e de consumo, unidade, janela de renovação e comportamento no limite. Identifique a conta ou organização responsável pela cota e documente o tratamento de convites pendentes, cancelamentos e consumo já registrado.
3. Mapeie a fonte de verdade das assinaturas e defina quando upgrades, downgrades, cancelamentos e períodos de tolerância alteram o acesso. Documente o tratamento de contas existentes acima do novo limite e as regras de exceção com vigência e trilha de auditoria.
4. Entregue a matriz, os pontos de aplicação das regras, as lacunas com evidências e um plano de implantação com migração, reversão e critérios de aceite. Quando o pedido for de diagnóstico, encerre nesta etapa.

## Parte 2 — Implementação e testes

1. Reutilize a autorização do projeto. Valide identidade, vínculo com a conta, permissão sobre o recurso e acesso pelo plano no servidor. A interface pode exibir o plano e a cota disponível usando os mesmos critérios.
2. Versione as regras de plano quando necessário para preservar contratos de contas existentes. Aplique mudanças de assinatura de forma idempotente e proteja o estado contra eventos antigos ou fora de ordem. Se houver cache, defina invalidação e prazo máximo de propagação da revogação.
3. Faça a verificação do saldo e o registro de consumo em uma operação atômica. Identifique registros por conta, recurso e janela. Use uma chave de idempotência para tentativas repetidas da mesma operação. Quando o efeito envolver outro serviço, defina reserva, confirmação, liberação e reconciliação.
4. Aplique limites de assentos nas operações que alteram a ocupação. Defina a fronteira das janelas de consumo e o tratamento de eventos atrasados. Retorne motivo de bloqueio e, quando aplicável, saldo e data de renovação.
5. Teste funcionalidades permitidas e bloqueadas, isolamento entre contas, última unidade disponível, consumo concorrente, repetição de evento, renovação, upgrade, downgrade e fim da tolerância. Inclua falhas durante a operação e indisponibilidade da fonte de regras.
6. Entregue as alterações com evidências dos testes. Registre decisões sobre contas legadas e documente métricas de bloqueio, atraso na aplicação de mudanças de plano e divergência de consumo.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para um plano com limite de cinco usuários, aplique o limite no servidor, trate o rebaixamento de plano com usuários acima do limite e teste a contagem de uso em chamadas concorrentes.

## Skill relacionada

Use [subscription-billing](../subscription-billing/SKILL.md) para regras de cobrança, renovação e inadimplência que alimentam as decisões de acesso.

## Skills relacionadas

- [api-product-and-developer-portal](../api-product-and-developer-portal/SKILL.md) para planos e cotas de uma API pública.
- [product-pricing-and-packaging](../product-pricing-and-packaging/SKILL.md) para a estrutura de planos e limites.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
