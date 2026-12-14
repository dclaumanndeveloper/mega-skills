---
name: build-vs-buy-and-vendor-evaluation
description: "Use when deciding whether to build, buy, or adopt open source for a capability, and when evaluating vendors or tools: requirements, total cost, risks, security, exit strategy, and a recorded decision. Use para decidir entre construir, comprar ou adotar código aberto para uma capacidade e avaliar fornecedores ou ferramentas: requisitos, custo total, riscos, segurança, estratégia de saída e decisão registrada."
---

# Construir ou comprar e avaliação de fornecedores

Esta skill trata da **decisão de adotar uma solução externa ou construir**. A comparação técnica de arquiteturas fica em [architecture-tradeoff-analysis](../architecture-tradeoff-analysis/SKILL.md), licenças de dependências em [dependency-license-compliance](../dependency-license-compliance/SKILL.md), o planejamento de migração em [cloud-migration-planning](../cloud-migration-planning/SKILL.md), os controles de conformidade em [security-compliance-controls-and-evidence](../security-compliance-controls-and-evidence/SKILL.md) e o registro de decisões em [architecture-documentation-and-decisions](../architecture-documentation-and-decisions/SKILL.md). Aponte onde a revisão jurídica ou de compras é necessária.

## Parte 1 — Leitura e diagnóstico

1. Defina a necessidade, não a solução: o problema, quem o tem, os resultados esperados, as restrições (prazo, orçamento, regulação, integrações) e o que é diferencial do negócio. Capacidades que diferenciam o produto tendem a justificar construir; as genéricas, comprar ou adotar.
2. Levante as alternativas: construir, comprar produto ou serviço, adotar código aberto (com ou sem suporte comercial) e não fazer nada. Inclua o que a equipe já usa.
3. Defina requisitos obrigatórios e desejáveis com pesos antes de olhar os fornecedores, e critérios de eliminação (segurança, localização de dados, licença, suporte, estabilidade).
4. Estime o custo total em um horizonte de três a cinco anos: licenças ou hospedagem, implantação, integração, treinamento, operação, manutenção, atualizações e o custo de sair. Para construir, inclua a equipe permanente que a solução exige.
5. Avalie risco: maturidade e saúde do fornecedor ou da comunidade, dependência e aprisionamento, desempenho e escala, segurança e privacidade (contrato de tratamento de dados, certificações, histórico de incidentes) e continuidade se o fornecedor sumir.

Em **modo somente leitura**, entregue os achados sobre uma decisão ou fornecedor existente no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar o projeto.

## Parte 2 — Implementação e validação

1. Teste com uma prova de conceito curta e com critérios de sucesso definidos antes, usando dados e cenários reais, e meça integração, desempenho e esforço, não apenas a demonstração do fornecedor.
2. Pontue as alternativas em uma matriz com os pesos acordados, verifique referências de clientes parecidos e confirme preços por escrito, incluindo reajuste, limites de uso e custos de excesso.
3. Revise o contrato com a área responsável: níveis de serviço e remédios, propriedade e portabilidade dos dados, subprocessadores, direito de auditoria, prazo e condições de rescisão e plano de saída.
4. Planeje a saída desde o início: como exportar os dados, que partes do sistema dependem do fornecedor e o que seria preciso para trocá-lo. Isole a integração em uma camada própria.
5. Registre a decisão (contexto, alternativas, critérios, resultado, riscos aceitos e responsável) e uma data de revisão. Acompanhe depois da adoção custo real, uso e problemas contra o que foi previsto.

## Entrega

Entregue o problema e os requisitos com pesos, a comparação das alternativas, o custo total estimado com hipóteses, o resultado da prova de conceito, a avaliação de riscos, o plano de saída e o registro da decisão com a revisão prevista.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para escolher um serviço de autenticação, defina os requisitos com pesos, compare construir com dois fornecedores e uma opção de código aberto em custo total de cinco anos, valide em uma prova de conceito com os fluxos reais, confira a exportação de usuários e registre a decisão.

## Skills relacionadas

- [architecture-tradeoff-analysis](../architecture-tradeoff-analysis/SKILL.md) para a comparação técnica das alternativas.
- [dependency-license-compliance](../dependency-license-compliance/SKILL.md) para a licença de componentes de código aberto.
- [third-party-risk-management](../third-party-risk-management/SKILL.md) para acompanhamento após a contratação.
- [security-compliance-controls-and-evidence](../security-compliance-controls-and-evidence/SKILL.md) para exigências de segurança e conformidade do fornecedor.
- [business-case-and-proposal-writing](../business-case-and-proposal-writing/SKILL.md) para transformar a decisão em caso de negócio.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
