---
name: course-content-localization
description: "Use when adapting a course, learning path, or training materials to other languages and regions, including terminology, examples, assessments, and LMS delivery. Use para adaptar cursos, trilhas e materiais de treinamento a outros idiomas e regiões: terminologia, exemplos, avaliações e entrega no LMS."
---

# Localização de conteúdo de cursos

Esta skill trata do **conteúdo pedagógico**. A localização de software fica em `../internationalization-and-localization/SKILL.md`, a de vídeos em `../video-localization-and-dubbing/SKILL.md` e a publicação no LMS em `../lms-course-publishing/SKILL.md`.

Para comparar traduções entre documentos e revisar terminologia com MQM, use [translation-quality-and-terminology-audit](../translation-quality-and-terminology-audit/SKILL.md).

## Parte 1 — Leitura e diagnóstico

1. Defina os idiomas, as regiões e o público de cada versão, a prioridade e o nível de adaptação: tradução fiel, adaptação cultural ou conteúdo regional próprio. Inventarie o curso: textos, slides, avaliações, exemplos, imagens com texto, vídeos, áudios, documentos, links, certificados e metadados.
2. Identifique o que depende de contexto: exemplos e casos locais, moedas, unidades, datas, nomes, leis e normas, plataformas e ferramentas disponíveis, piadas e referências culturais, e requisitos de acessibilidade por região.
3. Levante os recursos: glossário e terminologia existentes, responsáveis por revisão técnica e pedagógica, ferramentas de tradução, custo e prazo, e como as atualizações do curso de origem chegam às versões traduzidas.

Em **modo somente leitura**, entregue o inventário por idioma e a matriz `material | adaptação necessária | risco | responsável` e registre os achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Crie o glossário e o guia de estilo por idioma, com termos técnicos, nomes de ferramentas, tom e tratamento do aluno, e use-os em todos os materiais. Separe o texto do layout e dos arquivos de mídia para traduzir sem refazer o curso.
2. Traduza e adapte com revisão por pessoa fluente e com conhecimento do assunto. Adapte exemplos, avaliações e referências ao contexto local sem mudar os objetivos de aprendizagem. Revise as questões de avaliação com atenção: a tradução não pode alterar a dificuldade, a resposta correta nem as pistas, e os critérios de correção seguem os de `../learning-assessment-design/SKILL.md`.
3. Localize imagens com texto, legendas e transcrições, formatos de data e número, e a leitura da esquerda para a direita ou da direita para a esquerda quando aplicável. Use `../video-localization-and-dubbing/SKILL.md` para vídeos e `../accessible-course-audit-and-remediation/SKILL.md` para garantir que cada versão continue acessível.
4. Mantenha a sincronia: versione o conteúdo de origem, marque o que mudou e atualize as versões traduzidas por diferença, com data da última sincronização por idioma. Evite versões que fiquem desatualizadas sem aviso ao aluno.
5. Valide cada versão no LMS com contas de teste: links, mídias, pontuação, certificados, idioma da interface e seleção do idioma pelo aluno. Faça uma leitura de ponta a ponta por revisor nativo, confirme que as avaliações funcionam como na origem e acompanhe o feedback e os resultados por idioma para corrigir problemas.

## Entrega

Entregue os materiais localizados, o glossário e o guia de estilo, o registro de sincronização por idioma, as evidências de validação no LMS e o plano de manutenção. Registre idiomas, materiais e públicos ainda não revisados.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para uma trilha em espanhol, traduza com o glossário, troque exemplos que dependem da legislação local, revise as questões para manter a mesma dificuldade, localize as legendas dos vídeos e valide o curso completo no LMS com uma conta de teste.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
