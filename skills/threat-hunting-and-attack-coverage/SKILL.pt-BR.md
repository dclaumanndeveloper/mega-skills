---
name: threat-hunting-and-attack-coverage
description: "Use when proactively looking for attacker activity that existing alerts miss, or measuring detection coverage against MITRE ATT&CK: hypothesis-driven hunts, telemetry gaps, threat intelligence indicators, and turning findings into detections (e.g. we have no alerts but suspect a compromise, which attacker techniques can we see, hunt for persistence or lateral movement, new threat report applies to us). Use para procurar de forma proativa atividade de atacantes que os alertas existentes não pegam, ou medir a cobertura de detecção contra o MITRE ATT&CK: caças orientadas por hipótese, lacunas de telemetria, indicadores de inteligência de ameaças e transformação dos achados em detecções (p. ex.: sem alertas mas suspeita de comprometimento, quais técnicas de atacantes conseguimos ver, caçar persistência ou movimento lateral, novo relatório de ameaça se aplica a nós)."
---

# Caça a ameaças e cobertura do ATT&CK

## Parte 1 — Leitura e planejamento

1. Defina o objetivo da caça: validar uma suspeita, testar uma técnica prioritária ou medir a cobertura. Registre o escopo autorizado (ambientes, contas, períodos), quem aprova o acesso aos dados e quais dados pessoais podem aparecer. Leia o inventário de ativos, as fontes de log e as detecções existentes.
2. Priorize técnicas pelo que importa ao ambiente: tecnologias em uso, ativos de maior valor, incidentes anteriores e relatórios de ameaça relevantes. Mapeie cada técnica do MITRE ATT&CK escolhida à telemetria que a revelaria e marque o que está coberto por detecção, o que só tem dados e o que não tem nem dados.
3. Escreva cada hipótese de forma testável: o comportamento esperado do atacante, onde ele deixaria rastro, a consulta que o mostraria, o que seria legítimo e o critério para considerá-la confirmada, refutada ou inconclusiva. Para indicadores de inteligência de ameaças, registre a fonte, a data, a confiança e a validade, e prefira comportamentos a indicadores isolados, como IPs e hashes, que envelhecem rápido.
4. Entregue as hipóteses, o mapa de cobertura com as lacunas de telemetria e o plano da caça. Em pedidos de análise, encerre com o relatório.

## Parte 2 — Execução e validação

1. Execute as consultas em modo somente leitura, com o escopo e a janela definidos. Registre a consulta exata, a versão dos dados, o período e o resultado de cada hipótese. Estabeleça a linha de base do comportamento normal antes de chamar algo de anômalo e anote as exceções legítimas conhecidas, como automações e contas de serviço.
2. Investigue cada resultado suspeito até concluir: confirmado, falso positivo explicado ou inconclusivo por falta de dado. Preserve a evidência conforme [incident-evidence-preservation](../incident-evidence-preservation/SKILL.md) e, diante de atividade maliciosa confirmada, acione [incident-response](../incident-response/SKILL.md) antes de qualquer mudança no ambiente.
3. Para cada hipótese refutada ou confirmada que possa se repetir, converta a consulta em detecção com [security-detection-engineering](../security-detection-engineering/SKILL.md), com testes e critério de falsos positivos. Aposente consultas que não trazem mais valor.
4. Para lacunas de telemetria, proponha a coleta necessária, o custo e a retenção, e priorize pelo risco da técnica não coberta. Diferencie ausência de evidência de ausência de atividade e registre isso em cada conclusão.
5. Valide a caça com uma simulação autorizada e inofensiva do comportamento, como um teste de ATT&CK em ambiente de teste ou um exercício coordenado, e confirme que a consulta ou a detecção a encontra. Use apenas alvos e técnicas autorizados.
6. Entregue o relatório com hipóteses, consultas, resultados, falsos positivos, detecções criadas, o mapa de cobertura antes e depois e as lacunas pendentes, com o plano para a próxima caça.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para verificar persistência em servidores Linux, formule a hipótese de novas tarefas agendadas e chaves SSH fora de uma mudança aprovada, consulte as fontes de log por 30 dias, descarte as criadas por automação conhecida, converta a consulta numa detecção testada e registre que contêineres efêmeros ainda não enviam logs.

## Skills relacionadas

- [security-detection-engineering](../security-detection-engineering/SKILL.md) para transformar achados em detecções.
- [security-audit-logging](../security-audit-logging/SKILL.md) para a telemetria que a caça consome.
- [incident-response](../incident-response/SKILL.md) para conduzir uma atividade maliciosa confirmada.
- [incident-evidence-preservation](../incident-evidence-preservation/SKILL.md) para preservar a evidência encontrada.
- [defensive-red-team](../defensive-red-team/SKILL.md) para validar a detecção com exercícios adversariais.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
