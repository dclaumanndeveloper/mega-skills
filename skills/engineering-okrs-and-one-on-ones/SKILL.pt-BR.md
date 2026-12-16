---
name: engineering-okrs-and-one-on-ones
description: "Use when managing an engineering team's goals and people: writing measurable OKRs, tracking progress, running one-on-ones, giving feedback, and supporting growth and workload (e.g. set quarterly OKRs for the team, 1:1 agenda, OKRs that are only task lists, how to give feedback, a report seems disengaged). Use para gerir metas e pessoas de um time de engenharia: escrever OKRs mensuráveis, acompanhar o progresso, conduzir 1:1, dar feedback e apoiar crescimento e carga de trabalho (p. ex.: definir OKRs trimestrais do time, pauta de 1:1, OKRs que são só listas de tarefas, como dar feedback, pessoa do time desmotivada)."
---

# OKRs e 1:1 em engenharia

Esta skill trata das **metas do time e da conversa regular com cada pessoa**. Use [engineering-metrics-and-delivery-performance](../engineering-metrics-and-delivery-performance/SKILL.md) para métricas de entrega, [product-prioritization-and-roadmapping](../product-prioritization-and-roadmapping/SKILL.md) para o que construir, [engineering-hiring-and-interviews](../engineering-hiring-and-interviews/SKILL.md) para contratação e [developer-onboarding-and-knowledge-transfer](../developer-onboarding-and-knowledge-transfer/SKILL.md) para quem acabou de entrar. Ela não substitui a orientação de RH ou jurídica sobre desempenho e questões trabalhistas.

## Parte 1 — Leitura e planejamento

1. Leia as metas da empresa e do produto, os OKRs e resultados do período anterior, o roadmap e a capacidade do time, incluindo afastamentos planejados e carga operacional. Identifique os poucos resultados que mais importam neste período.
2. Redija de dois a quatro objetivos qualitativos, ambiciosos e compreensíveis fora do time. Dê a cada um de dois a quatro resultados-chave que meçam um resultado, com linha de base, meta e prazo (por exemplo, "latência p95 do checkout de 1,8 s para 1,0 s"). Rejeite resultados-chave que sejam tarefas ou entregas ("migrar para X").
3. Confira o alinhamento com o nível acima e com os times vizinhos e nomeie dependências e responsáveis. Use métricas de entrega como evidência de resultados, nunca como metas para ranquear pessoas. Mantenha os OKRs separados da remuneração individual e das avaliações de desempenho.
4. Combine o método de pontuação (por exemplo, escala de 0 a 1 com meta em torno de 0,7 para metas ousadas, mais um nível de confiança) e a cadência de revisão.
5. Planeje os 1:1: um horário recorrente de 30 a 60 minutos (semanal ou quinzenal), um documento de pauta compartilhado e mantido pela pessoa e um local para anotações privadas com acesso restrito.

Em **modo somente leitura**, entregue os achados no esquema `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada` e não altere ferramentas de acompanhamento nem contate pessoas.

## Parte 2 — Implementação e validação

1. Publique os OKRs com responsáveis, linhas de base e um acompanhamento visível. Revise progresso e confiança a cada uma ou duas semanas na reunião que o time já tem e sinalize cedo os resultados-chave em risco, não só no fim do trimestre.
2. Em cada 1:1, deixe a pessoa propor a pauta primeiro. Cubra carga de trabalho e bloqueios, feedback nos dois sentidos, crescimento e carreira e bem-estar. Não use o tempo para atualizações de status que o acompanhamento ou a reunião diária já oferecem.
3. Dê feedback logo após o fato, de forma específica, baseada no comportamento observado e em seu impacto, com um pedido claro para o próximo passo. Reconheça o bom trabalho em público e trate preocupações em particular. Registre as ações combinadas e acompanhe-as na reunião seguinte.
4. Mantenha um plano de crescimento por pessoa com poucas metas, o apoio necessário e pontos de revisão. Use as anotações para preparar avaliações de desempenho e evitar surpresas. Encaminhe ao RH suspeitas de assédio, questões de saúde ou jurídicas em vez de tratá-las sozinho.
5. No fim do período, pontue cada resultado-chave com evidências, registre o que foi aprendido, encerre ou carregue objetivos de forma deliberada e colete a visão do time sobre o processo. Verifique se o número de metas se manteve pequeno e se elas mudaram decisões.
6. Trate as anotações dos 1:1 como dados pessoais confidenciais. Compartilhe só o que a pessoa concordou em compartilhar e retenha por um período definido.

## Entrega

Entregue o documento de OKRs com linhas de base, metas, responsáveis e método de pontuação, o acompanhamento e a cadência de revisão, o formato dos 1:1 com modelo de pauta e regras para as anotações e a revisão de fim de período com as lições aprendidas.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para um time de plataforma, troque "migrar o CI para o novo runner" pelo objetivo "Builds rápidos e confiáveis" com os resultados-chave "tempo mediano de CI de 18 para 8 minutos" e "falhas por testes instáveis de 12% para menos de 3% das execuções". Revise-os a cada duas semanas e use o 1:1 semanal para remover os bloqueios de cada pessoa.

## Skills relacionadas

- [engineering-metrics-and-delivery-performance](../engineering-metrics-and-delivery-performance/SKILL.md) para evidências de resultado e retrospectivas.
- [product-prioritization-and-roadmapping](../product-prioritization-and-roadmapping/SKILL.md) para escolher o que as metas cobrem.
- [engineering-hiring-and-interviews](../engineering-hiring-and-interviews/SKILL.md) para ampliar o time.
- [developer-onboarding-and-knowledge-transfer](../developer-onboarding-and-knowledge-transfer/SKILL.md) para as primeiras metas de quem entra.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
