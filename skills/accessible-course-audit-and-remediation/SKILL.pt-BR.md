---
name: accessible-course-audit-and-remediation
description: "Use when a digital course, LMS assessment, PDF, or training video needs an accessibility review or presents a barrier for learners using assistive technologies. Use ao auditar ou corrigir a acessibilidade de cursos digitais."
---

# Acessibilidade de cursos digitais

Para adaptar documentos para linguagem simples ou leitura fácil e testar a compreensão, use [plain-language-and-easy-read-production](../plain-language-and-easy-read-production/SKILL.md).

Para transcrever materiais em braille e preparar gráficos táteis, use [braille-and-tactile-graphics-production](../braille-and-tactile-graphics-production/SKILL.md).

Para auditar e corrigir a estrutura de acessibilidade de um PDF existente, use [pdf-accessibility-audit-and-remediation](../pdf-accessibility-audit-and-remediation/SKILL.md).

Para auditar e corrigir a acessibilidade de arquivos Office existentes, use [office-document-accessibility-remediation](../office-document-accessibility-remediation/SKILL.md).

Para recuperar, converter e validar a estrutura de equações acessíveis, use [accessible-math-and-scientific-notation](../accessible-math-and-scientific-notation/SKILL.md).

Para criar pranchas de comunicação aumentativa e alternativa e agendas visuais, use [augmentative-and-alternative-communication](../augmentative-and-alternative-communication/SKILL.md).

## Parte 1 — Leitura e diagnóstico

1. Inventarie páginas, anexos, vídeos, avaliações e ferramentas externas. Mapeie as jornadas de matrícula, acesso ao material, entrega, consulta de nota e conclusão. Identifique a versão do curso, os perfis de acesso e o que pode ser corrigido no conteúdo, no tema do LMS ou com o fornecedor.
2. Use a [WCAG 2.2](https://www.w3.org/TR/WCAG22/) como referência para critérios aplicáveis dos níveis A e AA. Combine verificações automatizadas com testes manuais usando uma conta de aluno. Registre navegador, tecnologia assistiva e escopo testado. Percorra as jornadas usando teclado e leitor de tela. Verifique foco visível e desobstruído, ordem de navegação, armadilhas de teclado e retorno de foco ao fechar diálogos ou sair de componentes incorporados. Teste zoom, refluxo, contraste, títulos, nomes de controles, instruções e mensagens de erro.
3. Em PDFs, verifique se o texto pode ser lido, além de idioma, marcação semântica, ordem de leitura, imagens, tabelas e campos de formulário. Em vídeos, confira controles por teclado, precisão e sincronização das legendas, identificação de falantes, sons relevantes e acesso à informação visual necessária. Em avaliações, teste as acomodações do temporizador quando aplicáveis, o comportamento ao expirar, a preservação das respostas ao retomar, o envio, a pontuação e o retorno de notas e feedback.
4. Registre localização, passos de reprodução, impacto, critério aplicável, evidência e responsável por cada achado. Dê prioridade a barreiras que impedem uma etapa obrigatória. Se a auditoria cobrir uma amostra, delimite a cobertura e mantenha as verificações restantes como pendentes. Uma varredura automatizada sem alertas não comprova conformidade.

## Parte 2 — Implementação e validação

1. Corrija em uma cópia de teste. Use `accessibility-audit-and-remediation` para componentes web e `accessible-media-production` para legendas descritivas e audiodescrição. Corrija PDFs na fonte quando disponível. Em digitalizações, revise o reconhecimento de texto e valide estrutura, ordem de leitura e equivalência do conteúdo, inclusive se disponibilizar uma versão em HTML.
2. Para ferramentas externas, corrija a configuração ou encaminhe o defeito ao fornecedor com evidência reproduzível. Quando houver uma barreira obrigatória, disponibilize um fluxo acessível equivalente antes da publicação e confirme que ele pode ser encontrado na plataforma de destino antes de entrar no componente com a barreira. Para avaliações, preserve os mesmos objetivos, acomodações de tempo, critérios de correção, acesso a feedback e efeitos sobre a conclusão do curso. Mantenha o fluxo afetado pendente se a equivalência ainda não tiver sido validada.
3. Repita as jornadas afetadas na visão de aluno com teclado e leitor de tela, incluindo abrir anexos e ferramentas incorporadas, enviar respostas e consultar resultados. Confira permissões, datas, notas e regras de conclusão com `lms-course-publishing`. Em turmas ativas, preserve entregas, tentativas e histórico acadêmico ao trocar ou atualizar atividades.

Entregue o relatório com escopo, achados, correções, evidências de reteste e pendências. Vincule qualquer declaração de conformidade aos critérios e às jornadas efetivamente avaliados.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Em um módulo com vídeos sem legendas e um PDF digitalizado como imagem, registre cada barreira com evidência, corrija legendas e texto alternativo, gere uma versão do PDF com texto selecionável e confirme a leitura com um leitor de tela.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
