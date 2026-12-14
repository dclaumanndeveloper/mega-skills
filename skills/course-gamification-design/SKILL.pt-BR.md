---
name: course-gamification-design
description: "Use when adding or reviewing gamification in a course, such as points, badges, levels, streaks, or leaderboards, to support learning goals without harming motivation or fairness. Use para adicionar ou revisar gamificação em cursos (pontos, selos, níveis, sequências e rankings) a serviço dos objetivos de aprendizagem, sem prejudicar a motivação nem a equidade."
---

# Gamificação em cursos

Esta skill trata de **mecânicas de jogo a serviço da aprendizagem**. A estrutura do curso fica em `../course-and-learning-path-design/SKILL.md`, as avaliações em `../learning-assessment-design/SKILL.md`, a análise de resultados em `../learning-analytics-and-course-improvement/SKILL.md`, a acessibilidade em `../accessible-course-audit-and-remediation/SKILL.md`, a integridade em `../assessment-integrity-and-academic-honesty/SKILL.md` e certificados em `../learning-credential-issuance/SKILL.md`.

## Parte 1 — Leitura e diagnóstico

1. Defina o objetivo de aprendizagem e o problema a resolver: baixa participação, abandono, prática insuficiente ou falta de feedback. Se o problema não é de engajamento, gamificação não é a solução.
2. Conheça o público (idade, contexto, motivação, acesso e restrições) e se há regras da instituição ou da legislação sobre dados de menores e ranking público.
3. Revise as mecânicas pela relação com o objetivo: recompensar a prática e o domínio (conclusão de atividades, revisão espaçada, progresso por competência) e não só o tempo gasto ou a quantidade de cliques. Cheque se pontos e selos refletem aprendizagem real e se podem ser obtidos por atalhos.
4. Avalie efeitos colaterais: motivação extrínseca que substitui o interesse, competição que desanima quem está atrás, ranking público que expõe desempenho, sequências (streaks) que punem imprevistos e mecânicas que exigem tempo ou dispositivos que nem todos têm.
5. Revise a coleta de dados: o que é registrado, por quanto tempo, quem vê e se há consentimento, conforme `../privacy-rights-and-consent-management/SKILL.md`.

Em **modo somente leitura**, entregue o diagnóstico e as recomendações, no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar o curso.

## Parte 2 — Implementação e validação

1. Ligue cada mecânica a um objetivo mensurável: selos por competência demonstrada, níveis por domínio de módulos, feedback imediato e metas pessoais. Prefira progresso contra si mesmo a ranking, ou ofereça rankings opcionais, por turma e sem nomes reais.
2. Evite recompensar o que é fácil de manipular, defina limites e verificações contra uso de atalhos e mantenha regras claras e estáveis, publicadas para os alunos.
3. Garanta acessibilidade e alternativas: sem depender de cor ou de tempo, com formas equivalentes de obter reconhecimento e sem penalizar ausências justificadas.
4. Faça um piloto com um grupo, meça participação, conclusão, resultados de avaliação e percepção dos alunos, e compare com um grupo sem a mecânica quando possível. Remova o que não melhora a aprendizagem ou que causa dano.
5. Registre as decisões, os dados coletados, o prazo de retenção e como os alunos podem optar por não participar.

## Entrega

Entregue as mecânicas ligadas aos objetivos, as regras publicadas, as salvaguardas (acessibilidade, privacidade, equidade), o plano de piloto e as métricas, e o que ainda não foi testado com alunos.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Em um curso de programação com baixa conclusão, troque pontos por tempo online por selos concedidos ao passar em exercícios com correção automática, dê metas semanais pessoais, deixe o ranking opcional e confirme no piloto que a conclusão sobe sem queda nas notas.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
