---
name: architecture-tradeoff-analysis
description: "Use when a team must choose between software architecture options, resolve conflicting quality requirements, or validate an uncertain architecture decision. Use ao comparar alternativas arquiteturais e validar seus trade-offs."
---

# Avaliação de trade-offs arquiteturais

## Parte 1 — Leitura e diagnóstico

1. Defina a decisão, o escopo, os responsáveis e o prazo. Registre a arquitetura atual como referência quando existir. Identifique o que motivou a mudança e quais restrições de segurança, conformidade, compatibilidade, orçamento ou equipe limitam as opções.
2. Converta requisitos em cenários com estímulo, condições de execução, resultado esperado e critério mensurável. Por exemplo, para um pico de tráfego, especifique a carga, a janela de medição e os limites de latência e erros. Para entrega independente, especifique quais equipes e componentes precisam publicar sem coordenação e qual atraso é aceitável.
3. Separe critérios obrigatórios de preferências. Compare opções viáveis considerando qualidade, custo de mudança e operação, modos de falha, reversibilidade e capacidade da equipe. Diferencie medições, estimativas e hipóteses. Se usar pesos, registre sua origem e verifique se mudanças plausíveis de peso ou estimativa alteram a escolha. Um bom resultado agregado não compensa a violação de um requisito obrigatório.
4. Identifique quais incertezas podem mudar a decisão e selecione o menor experimento representativo para testá-las. Em modo somente leitura, entregue a matriz, as lacunas de evidência e o plano de validação sem alterar código, configuração ou dados.

## Parte 2 — Implementação e validação

1. Prepare um protótipo ou ensaio reversível para o ponto de maior incerteza. Defina antes da execução o cenário, a referência, os critérios de parada e a evidência necessária. Proteja dados e recursos do ambiente do projeto e use dados autorizados ou sintéticos.
2. Compare a referência e as opções sob condições equivalentes de carga, volume de dados, recursos e dependências. Registre versões, parâmetros, warm-up e número de repetições quando relevantes. Para latência, confira a distribuição e os percentis adequados. Para disponibilidade, ensaie os modos de falha relevantes. Para entrega, avalie também dependências operacionais e o esforço de reversão.
3. Reavalie os resultados contra os critérios e documente limitações, variação entre rodadas e hipóteses ainda abertas. Quando a incerteza permitir conclusões diferentes, registre o empate ou a decisão provisória com seu prazo e a próxima evidência necessária. Separe a conclusão do experimento de qualquer autorização para implantar a opção.
4. Registre a decisão em um ADR com contexto, opções, evidências, consequências, responsável e gatilhos observáveis de revisão. Use `architecture-documentation-and-decisions` para o registro e `load-and-capacity-testing` quando o experimento envolver carga.

Entregue a matriz de comparação, os resultados reproduzíveis, o ADR e as etapas de adoção ou revisão acordadas.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para decidir entre fila gerenciada e broker próprio, escreva cenários mensuráveis (pico de 5 mil mensagens por segundo, perda zero, recuperação em 10 minutos), pontue as duas opções contra cada cenário, valide a mais incerta com um protótipo medido e registre a decisão com o custo de reverter.

## Skills relacionadas

- [long-running-operation-architecture](../long-running-operation-architecture/SKILL.md) Operações assíncronas de longa duração.
- [distributed-consistency-architecture](../distributed-consistency-architecture/SKILL.md) Consistência distribuída.
- [service-mesh-architecture](../service-mesh-architecture/SKILL.md) Arquitetura de service mesh.
- [distributed-coordination-and-leader-election](../distributed-coordination-and-leader-election/SKILL.md) Coordenação distribuída e eleição de líder.
- [build-vs-buy-and-vendor-evaluation](../build-vs-buy-and-vendor-evaluation/SKILL.md) para decidir entre construir e comprar.
- [stakeholder-communication-and-status-reporting](../stakeholder-communication-and-status-reporting/SKILL.md) para levar a decisão técnica às partes interessadas.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
