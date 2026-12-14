---
name: customer-feedback-and-voice-of-customer
description: "Use when collecting and analyzing customer feedback (surveys, NPS, support tickets, reviews) and turning it into prioritized product and engineering decisions, and organizing the support operation (triage, knowledge base, escalation to engineering). Use para coletar e analisar o feedback de clientes (pesquisas, NPS, tickets de suporte, avaliações) e transformá-lo em decisões priorizadas de produto e engenharia, e para organizar a operação de suporte (triagem, base de conhecimento, escalonamento)."
---

# Feedback de clientes e voz do cliente

Esta skill trata de **ouvir clientes em escala e agir**. Testes com usuários ficam em [usability-testing-and-ux-research](../usability-testing-and-ux-research/SKILL.md), eventos de uso em [product-analytics-instrumentation](../product-analytics-instrumentation/SKILL.md), o planejamento do que entra no backlog em [agile-planning-and-estimation](../agile-planning-and-estimation/SKILL.md), a classificação de textos em [text-classification-and-nlp-pipelines](../text-classification-and-nlp-pipelines/SKILL.md) e a privacidade em [privacy-rights-and-consent-management](../privacy-rights-and-consent-management/SKILL.md).

## Parte 1 — Leitura e planejamento

1. Defina o que se quer aprender (por que clientes cancelam, o que atrapalha a primeira semana, quais recursos faltam) e quem decide com o resultado. Liste as fontes existentes: tickets de suporte, pesquisas, avaliações em lojas, comentários em redes, conversas de vendas e dados de cancelamento.
2. Avalie o viés de cada fonte: quem responde (clientes muito satisfeitos ou muito irritados), quem nunca escreve e canais com público específico. Combine fontes e use dados de uso para conferir o que se diz com o que se faz.
3. Escolha o instrumento: pergunta de satisfação padronizada (NPS, CSAT ou esforço) logo após a ação relevante, com pergunta aberta curta e frequência controlada para não cansar o cliente. Escreva perguntas neutras, uma ideia por pergunta, e defina antes como o resultado será usado.
4. Verifique a base de consentimento e a privacidade: finalidade, anonimização antes de compartilhar com a equipe, retenção e tratamento de dados pessoais que aparecem em textos livres.

Em **modo somente leitura**, entregue os achados sobre o processo atual de feedback no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar o projeto.

## Parte 2 — Implementação e validação

1. Padronize o registro: cada feedback com origem, data, segmento do cliente, produto ou área e texto original, em um local único e pesquisável.
2. Categorize por tema com um esquema simples e revisado (problema, pedido, elogio, dúvida), à mão em amostras ou com apoio de classificação automática validada, e conte por tema e por segmento, não só por volume total.
3. Quantifique o impacto: quantos clientes, qual receita ou risco de cancelamento, frequência e gravidade. Dê mais peso a problemas que bloqueiam o uso e a clientes do público-alvo do produto, e não ao pedido mais barulhento.
4. Transforme os temas em itens do backlog com a evidência anexada (citações representativas e números), o problema do cliente descrito sem presumir a solução e a métrica que mostrará a melhora.
5. Feche o ciclo: avise clientes que pediram algo quando for entregue, responda detratores com um contato real e publique o que mudou por causa do feedback.
6. Organize o suporte que gera esse feedback: defina categorias e prioridades de ticket com tempo de resposta por gravidade, scripts de triagem e critérios para escalar a engenharia (reprodução, versão, impacto e logs anexados, sem dados pessoais desnecessários). Transforme as perguntas repetidas em artigos de uma base de conhecimento com dono e data de revisão, e meça resolução no primeiro contato, tempo de resolução e tickets evitados pelos artigos.
7. Acompanhe tendências ao longo do tempo (por tema e segmento), o efeito das mudanças na satisfação e no cancelamento, e revise o próprio processo e as perguntas a cada trimestre.

## Entrega

Entregue as fontes e o viés de cada uma, o instrumento de coleta, o esquema de categorias, o relatório por tema e segmento com impacto, os itens priorizados no backlog com evidência e o plano de fechamento do ciclo com clientes e, quando o suporte estiver no escopo, as regras de triagem e escalonamento e a base de conhecimento.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se o cancelamento sobe, cruze os motivos informados no cancelamento com os tickets dos últimos 90 dias, categorize por tema, descubra que a importação de dados falha para clientes de um segmento, abra o item no backlog com as citações e avise esses clientes quando for corrigido.

## Skills relacionadas

- [usability-testing-and-ux-research](../usability-testing-and-ux-research/SKILL.md) para investigar os problemas a fundo com pessoas reais.
- [product-analytics-instrumentation](../product-analytics-instrumentation/SKILL.md) para confirmar com dados de uso o que o feedback indica.
- [agile-planning-and-estimation](../agile-planning-and-estimation/SKILL.md) para priorizar no backlog o que o feedback revelou.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
