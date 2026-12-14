---
name: learning-analytics-and-course-improvement
description: "Use when a published course needs a review of completion, participation, assessment outcomes, or learner feedback. Use quando houver dúvidas sobre abandono, dificuldades por módulo ou resultados após uma revisão do curso."
---

# Análise de aprendizagem e melhoria de cursos

## Parte 1 — Leitura e diagnóstico

1. Identifique a pergunta pedagógica, a versão do curso, as turmas e as fontes disponíveis no LMS. Prefira dados agregados de coleta autorizada. Quando precisar de registros individuais para deduplicar eventos ou conferir tentativas, limite o acesso e mantenha esses registros fora dos relatórios compartilhados. Registre fontes, filtros e data de extração para permitir a reprodução.
2. Defina o numerador, o denominador, o evento que conta como conclusão, os critérios de elegibilidade e o prazo de observação antes de calcular cada métrica. Para medir conclusão em 14 dias, inclua no denominador apenas alunos elegíveis com 14 dias completos de observação e conte no numerador quem concluiu dentro desse prazo. Separe inscrições que ainda não atingiram o prazo de observação e declare como foram tratadas desistências, transferências e matrículas de teste.
3. Verifique dados ausentes, eventos duplicados, sincronização de notas e mudanças nas regras do LMS. Compare turmas com o mesmo tempo desde a matrícula ou liberação do módulo e com critérios compatíveis. Informe tamanho da amostra, contagens e taxas quando a divulgação for permitida. Uma queda aparente pode refletir diferenças de calendário, perfil da turma ou instrumentação. Registre essas hipóteses e marque como inconclusivas comparações sem dados suficientes.
4. Cruze o funil por módulo com tentativas, entregas e feedback agregado para localizar pontos de dificuldade. Separe evidências de hipóteses e priorize os achados pelo impacto pedagógico e pela evidência disponível. Aplique a política de privacidade antes de compartilhar. Agregue ou suprima grupos pequenos e confira se totais, filtros, recortes sobrepostos ou exportações permitem reconstruir os valores suprimidos. Compartilhe apenas a versão revisada com o público autorizado.

## Parte 2 — Implementação e validação

1. Para cada mudança priorizada, defina a hipótese, o conteúdo afetado, a métrica principal, o período de avaliação e o critério de sucesso. Escolha também uma métrica que sinalize perda de qualidade, como desempenho na atividade final ao simplificar um exercício.
2. Revise aulas, exercícios ou pré-requisitos em uma cópia versionada. Use `course-and-learning-path-design` para revisar a sequência e `lms-course-publishing` para testar a jornada no LMS com contas de teste. Em turmas ativas, preserve entregas e notas. Valide links, navegação, rubricas e regras de progresso afetadas antes de publicar a revisão autorizada.
3. Compare a versão anterior e a revisada em turmas com critérios e janelas de observação equivalentes. Registre diferenças de composição, mudanças simultâneas e tamanho da amostra. Em comparações observacionais, descreva a associação observada e as explicações alternativas. Se a janela de avaliação ainda estiver aberta, registre a data de reavaliação e mantenha o resultado como pendente.

Entregue o diagnóstico agregado, as alterações realizadas ou propostas, o plano de medição e os resultados disponíveis. Indique se a evidência sustenta manter, ajustar ou reverter a revisão.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se a maioria dos alunos abandona no módulo três, compare conclusão e resultados por módulo, leia o feedback, proponha uma mudança (por exemplo, dividir o módulo) e meça o efeito na turma seguinte.
