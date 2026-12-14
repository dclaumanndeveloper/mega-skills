---
name: assessment-integrity-and-academic-honesty
description: "Use when protecting the integrity of course assessments with question banks, attempt rules, proctoring alternatives, plagiarism checks, and fair handling of suspected misconduct. Use para proteger a integridade de avaliações de cursos com bancos de questões, regras de tentativas, alternativas à supervisão, verificação de plágio e tratamento justo de suspeitas de fraude."
---

# Integridade de avaliações e honestidade acadêmica

Esta skill trata de **proteger a validade das avaliações**. O desenho das questões e das rubricas fica em `../learning-assessment-design/SKILL.md`, a publicação no LMS em `../lms-course-publishing/SKILL.md` e a acessibilidade em `../accessible-course-audit-and-remediation/SKILL.md`.

## Parte 1 — Leitura e diagnóstico

1. Defina o que a avaliação precisa provar e o risco de uma nota inválida: avaliação formativa, certificação ou requisito legal. Registre o formato (questões objetivas, trabalhos, projetos, provas práticas), o ambiente (presencial, online, com ou sem consulta) e as regras já comunicadas aos alunos.
2. Levante os pontos de fragilidade: banco de questões pequeno ou exposto, respostas previsíveis, tentativas ilimitadas, tempo excessivo, compartilhamento de chaves, trabalhos reaproveitáveis e acesso a assistentes de IA. Identifique quais riscos são aceitáveis para o tipo de avaliação.
3. Levante os controles e os dados envolvidos: aleatorização, janelas de tempo, supervisão, verificadores de similaridade, registros de tentativas e a base legal e a privacidade de qualquer monitoramento, que deve ser proporcional e informado. Verifique o efeito sobre alunos com necessidades de acessibilidade e com conexão limitada.

Em **modo somente leitura**, entregue a matriz `avaliação | risco de integridade | controle existente | lacuna` e registre os achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Prefira o desenho que reduz o incentivo e a oportunidade: avaliações autênticas e aplicadas, questões baseadas em cenários, bancos maiores com seleção aleatória, ordem aleatória, tentativas limitadas e janelas de tempo coerentes com a tarefa. Explicite as regras de colaboração e o uso permitido de ferramentas, inclusive IA, de forma clara e antes da avaliação.
2. Aplique os controles técnicos de forma proporcional ao risco, com alternativas para quem não pode usá-los. Use verificação de similaridade como sinal para revisão humana e nunca como prova. Evite monitoramento invasivo sem necessidade, minimize os dados coletados e defina retenção e acesso conforme `../privacy-rights-and-consent-management/SKILL.md`.
3. Defina o processo para suspeitas: critérios de evidência, quem revisa, direito do aluno de se manifestar, prazos, medidas graduais e registro, com decisão humana e sem acusação baseada apenas em uma ferramenta automática. Proteja a confidencialidade e evite viés contra grupos específicos.
4. Proteja os materiais: guarde chaves de resposta e bancos com acesso restrito, rotacione questões expostas, registre o acesso e planeje o que fazer quando houver vazamento, como invalidar questões e reavaliar com outro conjunto.
5. Valide em ambiente de teste com contas sintéticas: sorteio de questões, limites de tentativas e de tempo, comportamento com queda de conexão, acessibilidade dos controles e o fluxo de revisão de uma suspeita simulada. Meça a taxa de falsos positivos dos verificadores e o efeito sobre alunos legítimos e acompanhe as estatísticas por questão para detectar vazamentos.

## Entrega

Entregue as regras de integridade comunicadas aos alunos, a configuração dos controles, o processo de revisão de suspeitas, o plano de renovação do banco de questões e as evidências dos testes. Registre avaliações e públicos ainda não cobertos. Decisões disciplinares cabem à instituição, não à ferramenta.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Em uma prova online de certificação, amplie o banco de questões, sorteie e embaralhe por aluno, limite a duração e as tentativas, trate alertas de similaridade como pedido de revisão humana e ofereça alternativa acessível para quem não puder usar a verificação por câmera.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
