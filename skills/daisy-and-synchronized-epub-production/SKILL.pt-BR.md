---
name: daisy-and-synchronized-epub-production
description: "Use when producing DAISY talking books or EPUB 3 Media Overlays with synchronized narration, SMIL timing and text highlighting. Use para criar livros DAISY ou EPUB 3 com narração sincronizada, arquivos SMIL, destaque do texto e navegação acessível."
---

# Livros DAISY e EPUB 3 com narração sincronizada

## Parte 1 — Análise e planejamento

1. Confirme edição, idioma, público, leitores de destino e formatos solicitados. Verifique quais versões DAISY e recursos de Media Overlays os dispositivos aceitam. Para texto integral com áudio, selecione o perfil compatível e registre as limitações.
2. Preserve texto e gravações originais. Confira a ordem de leitura, capítulos, seções, listas, imagens, descrições, notas e marcadores de página contra a edição aprovada. Identifique omissões ou diferenças na narração.
3. Escolha frases ou parágrafos como unidades de destaque. Atribua IDs estáveis e prepare o mapa `ID | fragmento de texto | áudio | início | fim | estado`. Defina como navegar por notas, descrições e páginas de referência sem inventar paginação.
4. Verifique direitos sobre texto, narração e distribuição. Para clonagem, confirme consentimento específico para a obra, idioma e uso antes de processar a voz. Defina amostras e critérios de aceitação para sincronismo e navegação.

Em **modo somente leitura**, preserve os originais e grave apenas relatórios. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Use narração autorizada existente, grave ou sintetize a edição aprovada. Alinhe automaticamente o áudio final ao texto por alinhamento forçado. Use tempos relativos ao arquivo de áudio. Revise trechos de baixa confiança, repetições e mudanças de pronúncia. Realinhe após cortes ou recodificação que alterem os tempos.
2. Gere SMIL a partir do mapa conforme o perfil. Agrupe sequências em ordem de leitura e associe cada fragmento ao intervalo de áudio em um elemento `par`. Resolva caminhos relativos e IDs. Verifique início não negativo, fim posterior ao início, duração real, lacunas, sobreposições e cobertura do texto previsto.
3. No EPUB 3, vincule cada XHTML narrado ao SMIL pelo atributo `media-overlay` no manifesto OPF. Declare recursos, durações individuais e total, sumário e lista de páginas quando aplicável. Defina `media:active-class` e CSS com contraste e indicação além da cor. Preserve a leitura sem áudio.
4. No DAISY 3 com texto integral e áudio, gere DTBook, NCX, SMIL, áudio e pacote OPF com referências coerentes. Para DAISY 2.02, use NCC, conteúdo HTML e SMIL próprios do perfil. Mantenha saídas separadas e confira os destinos de navegação em cada pacote.
5. Execute EPUBCheck e Ace by DAISY no EPUB. Para DAISY, use um validador compatível com a versão escolhida. Registre ferramentas, versões, avisos e erros. Corrija e repita. Não declare conformidade com base apenas em verificações automáticas.
6. Abra cada pacote em leitor compatível. Confira destaque e áudio no início, meio, fim e transições. Teste pausa, retomada, mudança de velocidade, saltos por capítulo, seção e página disponível, notas e retorno. Verifique navegação por teclado e leitor de tela. Registre limitações por aplicativo e testes pendentes.

## Entrega

Entregue os pacotes solicitados, mapa de sincronização, fontes editáveis autorizadas e resultados por formato e leitor. Distinga arquivos produzidos, testes executados e validações indisponíveis.
Em revisão ou auditoria completa, gere relatório técnico em `.md` e `.pdf` conforme project-review-router. Se indisponível, renderize o Markdown em PDF com resumo, evidências, severidade, ações e limites. Confira ambos os arquivos.

### Exemplo

Se o destaque adiantar após a remoção de uma pausa, realinhe os segmentos afetados, atualize as durações e teste a passagem para o capítulo seguinte.

## Skills relacionadas

- [ebook-layout-and-publishing](../ebook-layout-and-publishing/SKILL.md)
- [audiobook-production-and-mastering](../audiobook-production-and-mastering/SKILL.md)
- [illustrated-childrens-book-production](../illustrated-childrens-book-production/SKILL.md)
- [authorized-voice-cloning](../authorized-voice-cloning/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
