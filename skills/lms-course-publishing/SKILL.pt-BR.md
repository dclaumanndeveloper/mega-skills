---
name: lms-course-publishing
description: "Use when publishing, importing, migrating, or validating a course in an LMS such as Moodle or Canvas. Use quando uma trilha pronta precisa ser publicada ou migrada para um LMS."
---

# Publicação e validação de cursos em LMS

## Parte 1 — Leitura e planejamento

1. Receba a trilha de `course-and-learning-path-design` ou o curso existente. Inventarie módulos, arquivos, links, atividades, avaliações, rubricas, pré-requisitos e regras de conclusão. Registre pesos, escalas, tentativas, nota mínima e política de atividades pendentes.
2. Identifique o LMS, a versão ou configuração da instância, permissões e ambiente de teste. Consulte a documentação da plataforma. Confirme os formatos aceitos e teste uma amostra antes de converter todo o curso. Considere backup e restauração nativos para transferências compatíveis, Common Cartridge para conteúdo e QTI para bancos de questões, conforme suporte confirmado. Verifique suporte e versão de SCORM quando houver pacotes, incluindo registro de progresso e devolução de notas. Mapeie o que precisa ser recriado na plataforma de destino.
3. Faça um mapa de origem para destino e defina os critérios de aceite. Para um curso existente, documente o estado inicial, o responsável pela reversão e como restaurar as configurações sem perder novas entregas. Use contas sintéticas e uma exportação restrita ao conteúdo. Inspecione o pacote e anexos em busca de dados de alunos, incluindo entregas, notas, comentários e usuários de exemplo reais.

4. Quando o histórico for requisito, defina se ficará acessível na origem ou se exige uma migração autorizada em separado, com acesso restrito. Para uma transferência, valide o mapeamento entre alunos e atividades e reconcilie notas, tentativas e progresso. Mantenha a publicação pendente se algum registro obrigatório ficar indisponível.

## Parte 2 — Implementação e testes

1. Importe ou configure o curso em teste com visibilidade restrita. Registre o destino, a versão do pacote e o identificador da importação quando disponível. Se houver timeout, consulte o estado do processamento e compare os itens já importados com o inventário. Somente repita após confirmar o término e reconciliar importações parciais, ou use uma cópia de teste limpa para evitar duplicações.
2. Com contas de teste de aluno e instrutor, confira visibilidade, ordem dos módulos, links, anexos, datas e fuso horário. Valide navegação por teclado e legendas quando aplicável. Envie uma atividade, corrija-a na visão do instrutor e confira a nota e o feedback na visão do aluno. Teste aprovação, reprovação e pré-requisitos incompletos. Para SCORM, confira abertura, retomada, conclusão e sincronização de notas conforme a configuração.
3. Registre testes aprovados, falhas e verificações pendentes, com evidências sem dados pessoais. Corrija as falhas e repita os testes afetados. Publique em produção quando isso estiver autorizado e os critérios de aceite forem atendidos. Após a publicação, verifique visibilidade, acesso de aluno e a primeira atividade. Se houver um problema crítico, execute o plano de reversão aplicável ou restrinja a visibilidade e preserve os registros gerados.

Entregue o mapa de migração, a versão do pacote ou identificação do curso, o resultado dos testes e o estado da publicação. Quando faltar uma instância de teste, entregue o pacote ou plano com as verificações de plataforma marcadas como pendentes.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Ao migrar um curso do Google Drive para o Moodle, inventarie módulos, quizzes e regras de conclusão, importe primeiro um módulo de amostra em um ambiente de teste, confira pesos e pré-requisitos com uma conta de aluno e só então publique o restante, com o plano de reversão definido.

## Skills relacionadas

- [course-and-learning-path-design](../course-and-learning-path-design/SKILL.md) para estruturar trilhas e módulos antes de publicar.
- [learning-credential-issuance](../learning-credential-issuance/SKILL.md) para emitir certificados e credenciais na conclusão.
- [learning-analytics-and-course-improvement](../learning-analytics-and-course-improvement/SKILL.md) para analisar resultados e melhorar o curso.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
