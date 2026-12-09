---
name: post-incident-review-and-runbooks
description: "Use when running a blameless post-incident review, tracking corrective actions to completion, or writing and testing on-call runbooks after an incident. Use para conduzir a revisão pós-incidente sem culpados, acompanhar ações corretivas até a conclusão e escrever e testar runbooks de plantão."
---

# Revisão pós-incidente e runbooks

Esta skill começa **depois** da recuperação. A triagem, a mitigação e o relatório do incidente ficam em `../incident-response/SKILL.md`; alertas e roteamento em `../incident-monitoring-setup/SKILL.md`.

## Parte 1 — Leitura e diagnóstico

1. Reúna as fontes do incidente: relatório e linha do tempo, alertas, métricas, logs, mudanças recentes, comunicações e decisões tomadas. Preserve evidências e remova dados sensíveis dos materiais compartilhados. Para incidentes de segurança, siga também `../incident-evidence-preservation/SKILL.md`.
2. Reconstrua a linha do tempo com horários e fuso. Separe fatos verificados, hipóteses e lacunas, e marque os pontos de detecção, decisão, mitigação e recuperação. Meça o tempo até detectar, responder e recuperar, e o impacto em usuários e em orçamento de erros, com `../slo-and-error-budget/SKILL.md` quando houver SLO.
3. Analise os fatores contribuintes em vez de um único culpado. Considere detecção, alertas, runbooks, ferramentas, mudanças, dependências, carga de trabalho, comunicação e decisões tomadas com a informação disponível na hora. Use linguagem sobre sistemas e processos, não sobre pessoas.
4. Levante os runbooks e a documentação de plantão existentes para o serviço: se existem, se estão atuais, se foram usados no incidente e onde falharam ou faltaram.

Em **modo somente leitura**, entregue o rascunho da revisão e o diagnóstico dos runbooks e registre os achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Conduza a revisão com os envolvidos e o responsável do serviço. Registre linha do tempo, impacto, fatores contribuintes, o que funcionou, o que foi sorte e as perguntas ainda abertas. Marque como causa confirmada somente o que tiver evidência.
2. Transforme as conclusões em ações corretivas e preventivas verificáveis. Cada ação tem responsável, prazo, critério de conclusão, prioridade e o risco que reduz. Prefira ações que removam a classe de falha, como automação, limites e testes, a lembretes e treinamentos. Registre as ações no rastreador do projeto, e não apenas no documento da revisão.
3. Escreva ou corrija runbooks para os cenários que o incidente expôs: sintomas e alertas associados, verificações iniciais, ações seguras e reversíveis em ordem, critérios de escalonamento, contatos e como confirmar a recuperação. Mantenha-os curtos, com comandos copiáveis e com identificação clara das etapas que exigem autorização.
4. Teste os runbooks em ambiente isolado ou em um exercício, com alguém que não os escreveu. Registre onde o texto confundiu ou falhou e corrija. Vincule cada alerta acionável ao seu runbook.
5. Acompanhe as ações até a conclusão, com revisão periódica das atrasadas, e confirme o efeito com evidência, como um teste que reproduz a falha ou um alerta que dispara no cenário. Compartilhe as lições com as equipes afetadas e consulte incidentes parecidos antes de fechar a revisão.

## Entrega

Entregue a revisão final, a linha do tempo, os fatores contribuintes, as ações com responsáveis e prazos, os runbooks testados e o plano de acompanhamento. Registre perguntas abertas e ações sem responsável definido. Não atribua culpa a pessoas nem compartilhe dados sensíveis fora do escopo autorizado.

### Exemplo

Após uma falha causada por uma fila saturada, registre por que o alerta disparou tarde, crie a ação de ajustar o limite e um teste de carga, e escreva um runbook para esvaziar a fila com segurança. Peça a outra pessoa da equipe para executá-lo em homologação e corrija os passos que ela não conseguiu seguir.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
