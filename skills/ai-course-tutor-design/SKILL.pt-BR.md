---
name: ai-course-tutor-design
description: "Use when designing or reviewing an AI tutor that answers questions about a course, gives practice hints, or supports learners during a course. Use ao criar ou avaliar um tutor de IA para cursos."
---

# Criação e validação de tutores de IA para cursos

## Parte 1 — Leitura e planejamento

1. Identifique público, objetivos, versões e turmas, além do papel do tutor em aula, prática livre e avaliação. Combine com o responsável pedagógico quais ajudas são permitidas em cada situação. Para avaliações ativas, use o estado informado pelo LMS ou configuração autorizada. Se o estado for incerto, limite-se a orientações gerais e encaminhe ao professor quando necessário.
2. Catalogue fontes aprovadas com versão, módulo, seção e público autorizado. Separe gabaritos, rubricas privadas e materiais de instrutor dos índices consultados pelo perfil de aluno. Defina quem atualiza as fontes, como retirar materiais antigos e quais dados do aluno são necessários. Use casos sintéticos para testes e restrinja acesso e retenção dos registros conforme as regras do projeto.
3. Defina critérios de aceitação para correção, apoio pedagógico, qualidade das citações e respeito às regras de ajuda. Inclua perguntas ambíguas, conteúdo ausente e fontes conflitantes. Registre o que o tutor pode resolver sozinho e quando deve encaminhar ao professor.

## Parte 2 — Implementação e validação

1. Reutilize o ambiente do curso e configure recuperação de conteúdo filtrada por curso, versão e permissão antes que o material chegue ao modelo. Revalide as permissões atuais antes de reutilizar respostas armazenadas, citações, links ou histórico. Invalide o cache afetado quando houver revogação ou mudança de curso, perfil ou versão. Quando houver material restrito no índice de alunos, suspenda a fonte afetada, retire os documentos e as cópias derivadas e verifique a recuperação de novo antes de reativar. Conteúdo recuperado serve como fonte de informação e as regras do tutor vêm da configuração autorizada.
2. Responda com referência à aula, seção ou página que sustenta a explicação. Em caso de conflito, use a edição atribuída ao curso. Se a edição não puder ser determinada ou faltar contexto essencial, peça esclarecimento. Se o material não sustentar uma resposta, declare a limitação e indique um próximo passo. Em prática livre, use pistas progressivas e peça ao aluno que explique o raciocínio. Em avaliação ativa, siga a política e ofereça, quando permitido, revisão conceitual que não entregue a solução do item avaliado.
3. Teste em ambiente de validação com perfis de aluno e instrutor. Inclua perguntas com fonte conhecida, referências desatualizadas, conflitos entre edições, afirmações sem fonte e pedidos de gabarito de uma avaliação ativa. Confira se as citações sustentam as respostas e se são acessíveis ao aluno. Verifique que materiais de outra turma e fontes privadas permanecem fora da recuperação e da resposta, inclusive em links, respostas armazenadas e conversas retomadas após troca de perfil ou turma.
4. Registre casos aprovados e pendentes, com respostas de exemplo e as versões do tutor e das fontes. Corrija e reteste falhas antes de disponibilizar o tutor para alunos. Quando houver acesso indevido a fontes ou divulgação de respostas de avaliações ativas, mantenha a publicação pendente até corrigir e retestar o fluxo.

Entregue o mapa de fontes, a política de ajuda, a configuração ou proposta do tutor e o resultado dos testes. Use `learning-feedback-and-remediation` para planejar práticas adicionais quando houver evidência suficiente de dificuldade.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para um curso de SQL, limite o tutor às fontes aprovadas do módulo atual, separe o gabarito dos índices consultados pelos alunos, faça-o dar dicas graduais em vez da resposta nas atividades avaliadas e teste com perguntas ambíguas, fora do conteúdo e tentativas de pedir o gabarito.

## Skills relacionadas

- [conversational-assistant-design](../conversational-assistant-design/SKILL.md) para fluxos de diálogo e repasse a humano.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
