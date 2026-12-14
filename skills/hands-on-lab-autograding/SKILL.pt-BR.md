---
name: hands-on-lab-autograding
description: "Use when a hands-on lab needs automated grading or feedback for code, SQL queries, or notebooks. Use ao automatizar a correção de entregas em laboratórios práticos."
---

# Correção automática de laboratórios práticos

## Parte 1 — Leitura e planejamento

1. Leia o enunciado, os dados do laboratório e a rubrica. Relacione cada critério à evidência esperada, aos pontos, às condições de crédito parcial e ao feedback. Separe critérios que dependem de julgamento humano, como justificar uma decisão, e defina como encaminhar essas entregas.
2. Defina o contrato de submissão, os formatos aceitos, o ambiente suportado, o prazo, os limites de execução informados ao aluno e a política de tentativas. Planeje exemplos públicos e casos reservados, incluindo soluções equivalentes, resultados parciais e erros plausíveis.
3. Defina como distinguir resultado pedagógico, entrega inválida e falha técnica. Registre as versões do enunciado, da rubrica, dos dados e do avaliador usadas em cada tentativa. Defina quem pode revisar ou corrigir uma nota publicada.

## Parte 2 — Implementação e validação

1. Use um ambiente descartável e isolado por tentativa para código e notebooks não confiáveis. Restrinja privilégios, rede, acesso ao sistema de arquivos, tempo, CPU, memória e volume de saída. Use somente dados sintéticos e dependências aprovadas. Mantenha credenciais, resultados esperados e material reservado no componente confiável de correção. Se o ambiente isolado estiver indisponível, mantenha as entregas pendentes ou encaminhe para revisão autorizada.
2. Em código, verifique o comportamento e as propriedades exigidas. Em SQL, use um banco descartável com permissões compatíveis com a tarefa e compare valores, nulos e multiplicidade. Exija ordem quando prevista no enunciado. Em notebooks, execute a partir de um kernel limpo com dependências fixadas e valide as saídas exigidas pelo exercício, sem confiar em saídas salvas na entrega.
3. Calcule a pontuação por critério e explique o próximo passo em linguagem clara. Preserve os detalhes reservados dos testes e limite o que é devolvido a partir da saída da entrega. Registre o estado técnico e as evidências disponíveis. Quando houver falha de infraestrutura, preserve a submissão e mantenha a avaliação pendente para nova tentativa, sem publicar zero. Trate excesso de tempo como falha da entrega apenas quando o ambiente estiver saudável e o limite informado fizer parte do contrato.
4. Identifique a execução pela submissão e pela versão do avaliador. Concilie o estado da gravação no LMS antes de repetir uma publicação com resposta incerta. Reprocesse eventos duplicados sem publicar a nota duas vezes e preserve o histórico de reavaliações. Para tentativas concorrentes ou fora de ordem, aplique no LMS a regra definida de qual nota vale e confirme o registro após uma atualização autorizada.
5. Teste com entregas sintéticas corretas, equivalentes, parciais e inválidas. Inclua casos de borda que distingam uma solução aparentemente correta, além de timeout técnico, duplicação e reavaliação. Confirme o isolamento em ambiente de teste, o cálculo dos pontos, o feedback de aluno e a separação entre notas pendentes e definitivas. Use `learning-assessment-design` para revisar a rubrica e `lms-course-publishing` para validar a entrega no LMS.

Entregue o mapa entre critérios e verificações, a configuração do avaliador, os casos de teste e os resultados. Identifique integrações pendentes e os casos encaminhados para revisão humana.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para um laboratório de SQL, avalie a saída das consultas com casos públicos e reservados, dê crédito parcial por critério da rubrica, execute em um ambiente isolado com limite de tempo, registre a versão do enunciado e do avaliador em cada tentativa e permita reavaliação manual de uma nota.
