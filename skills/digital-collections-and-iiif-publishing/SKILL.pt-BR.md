---
name: digital-collections-and-iiif-publishing
description: "Use when digitizing cultural collections, cataloging digital objects with Dublin Core, aligning OCR or HTR and publishing searchable IIIF manifests. Use para digitalizar acervos culturais, catalogar objetos com Dublin Core, alinhar OCR ou HTR e publicar manifestos IIIF pesquisáveis."
---

# Digitalização de acervos culturais e publicação IIIF

Para comparar testemunhos e produzir uma edição crítica em TEI/XML, use [digital-scholarly-editions-and-tei](../digital-scholarly-editions-and-tei/SKILL.md).

## Parte 1 — Análise e planejamento

1. Inventarie coleções, objetos e páginas com identificadores estáveis. Registre ordem física, frente e verso, dimensões, suporte, conservação, procedência, idiomas e sistemas de escrita. Diferencie originais físicos de arquivos recebidos.
2. Confirme direitos de reprodução e acesso por item, incluindo imagens, metadados e transcrições. Separe materiais restritos ou com direitos incertos. Exija autorização para processamento externo e publicação por destino.
3. Selecione amostras por suporte e dificuldade. Defina resolução na escala original, perfil de cor, iluminação e critérios de foco, corte e legibilidade conforme o menor detalhe relevante. Encaminhe peças frágeis ao conservador.
4. Mapeie o catálogo local para Dublin Core. Defina campos obrigatórios, vocabulários controlados, política para valores desconhecidos, formatos de preservação e critérios de aceite para transcrição e acesso.

Em **modo somente leitura**, examine os materiais disponíveis e grave apenas relatórios. Não capture, reindexe ou publique. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Com equipamento autorizado, faça uma captura piloto com escala e referência de cor. Sem equipamento, entregue instruções ao operador e processe apenas arquivos disponíveis. Confira orientação, sequência, páginas ausentes e duplicatas antes de ampliar o lote.
2. Preserve originais e matrizes sem perdas com hashes SHA-256. Gere derivados em lotes retomáveis por ID. Registre transformações, falhas e correspondência entre matriz, imagem de acesso e página.
3. Aplique OCR a impressos e HTR a manuscritos com modelos adequados à escrita. Preserve coordenadas e texto bruto. Meça a taxa de erro de caracteres contra amostras transcritas por pessoas. Revise trechos incertos, marque ilegíveis e versione correções.
4. Exporte registros Dublin Core com identificador, título, autoria, data, assunto, idioma, origem e direitos quando conhecidos. Preserve qualificadores de incerteza e valide referências e IDs únicos.
5. Gere uma Collection da IIIF Presentation API 3 com um Manifest por objeto e um Canvas por vista na ordem original. Em cada Canvas, use items para a AnnotationPage de imagem com motivação painting na anotação. Vincule o serviço IIIF Image API 3 e valide info.json e dimensões.
6. Vincule transcrições em annotations por região do Canvas com fragmentos xywh em pixels. Ajuste coordenadas após cortes ou rotação. Indexe apenas texto permitido e conecte a busca ao visualizador. Confira se cada resultado abre a região correta.
7. Em ambiente privado, valide manifestos, imagens e links. Teste zoom de alta resolução, teclado, foco, leitor de tela, descrições e transcrição textual alternativa. Verifique que URLs diretas, miniaturas e buscas respeitam restrições.
8. Compare contagens e hashes com o inventário. Simule arquivo ausente e retomada sem duplicação. Publique somente versões autorizadas após aprovação dos testes. Confira o destino e mantenha a versão anterior para reversão.

## Entrega

Entregue inventário, perfil de captura, registros, matrizes disponíveis, derivados, manifestos, visualizador, índice e resultados conforme o escopo. Liste lacunas e testes não executados. Em revisão ou auditoria completa, gere relatório técnico em `.md` e `.pdf` seguindo project-review-router. Em instalação parcial, siga este fluxo e renderize o Markdown em PDF com resumo, evidências, severidade, ações e limites. Confira os arquivos e informe falhas de geração.

### Exemplo

Para uma carta de duas faces, crie um Manifest com dois Canvases. Pesquise uma palavra do verso e confira se o visualizador destaca a linha correta.

## Skills relacionadas

- [web-content-archiving-and-preservation](../web-content-archiving-and-preservation/SKILL.md)
- [interactive-audio-guide-production](../interactive-audio-guide-production/SKILL.md)
- [image-production-and-editing](../image-production-and-editing/SKILL.md)
- [cms-content-migration-and-validation](../cms-content-migration-and-validation/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
