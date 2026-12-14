---
name: user-acceptance-testing
description: "Use when business representatives need to validate a release candidate with realistic workflows and record formal acceptance, conditional acceptance, or rejection. Use para conduzir homologação com usuários e registrar a decisão de aceite do negócio."
---

# Homologação com usuários e aceite de negócio

## Parte 1 — Leitura e planejamento

1. Identifique o build candidato, as mudanças, o responsável de negócio autorizado a dar o aceite e os representantes dos perfis afetados. Combine o ambiente, as contas e os dados de teste sintéticos ou autorizados.
2. Transforme os requisitos de negócio em cenários com responsável pela validação, estado inicial, tarefa, resultado observável e critério de aceite vinculado. Cubra jornadas críticas, exceções relevantes e passagens entre perfis. Defina quais cenários precisam passar e quem pode aceitar exceções.
3. Combine os critérios de aceite, aceite com ressalvas ou reprovação e quando um novo build exige revalidação ou novo aceite. Em pedidos somente de planejamento, entregue a matriz de cenários e as decisões em aberto.

## Parte 2 — Execução e registro do aceite

1. Peça aos representantes designados que executem os cenários no ambiente de teste. Registre build, ambiente, perfil, resultado e evidência sanitizada por cenário. Sinalize os cenários bloqueados ou não executados e identifique quem deve resolver cada impedimento.
2. Encaminhe defeitos para triagem com [qa-planning-and-exploratory-testing](../qa-planning-and-exploratory-testing/SKILL.md). Revalide os cenários afetados no build corrigido e registre quais resultados anteriores continuam válidos.
3. Peça ao responsável de negócio autorizado que registre o aceite, o aceite com ressalvas ou a reprovação para o build específico. Para ressalvas, registre a limitação aceita, a mitigação, o responsável, o prazo e a verificação de acompanhamento. Se a decisão ainda não tiver sido registrada, indique aceite pendente.
4. Entregue a matriz de cenários, as evidências, os defeitos em aberto e a decisão assinada ou pendente para [release-readiness-review](../release-readiness-review/SKILL.md).

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para uma nova rotina de aprovação de faturas, peça a um solicitante e a um aprovador do financeiro que confirmem que a fatura chega à pessoa certa e que uma fatura devolvida pode ser corrigida e reenviada. Registre a decisão do responsável financeiro para o build testado.

Em instalação parcial, use os processos equivalentes de triagem e revisão pré-release do projeto e registre as pendências.
