---
name: music-and-effects-international-mixing
description: "Use when preparing a fully filled international music and effects (M&E) mix for dubbing, restoring missing production effects and checking dialogue bleed. Use para preparar trilhas internacionais de música e efeitos para dublagem, reconstruir sons perdidos e verificar resíduos de fala."
---

# Mixagem internacional de música e efeitos (M&E)

## Parte 1 — Análise e planejamento

1. Confirme a versão aprovada da imagem e da mixagem original. Obtenha a especificação da distribuidora para formatos, ordem dos canais, níveis, início, duração e faixas opcionais. Registre requisitos desconhecidos como pendentes.
2. Inventarie diálogos, música, efeitos, Foley, ambiências, som direto e retornos de reverberação. Confira sincronismo, taxa de amostragem e roteamento. Escute a referência com e sem a faixa de diálogos para localizar sons de cena que desaparecem junto com a voz.
3. Mapeie cada ocorrência em `ID | cena | entrada e saída | evento | fonte | decisão | substituição | estado`. Identifique falas em rádios, televisores, multidões e ecos. Conforme as regras do destino, classifique canto, respirações, esforços e vozes de fundo para manter, retirar ou entregar em faixa opcional.
4. Priorize gravações isoladas e alternativas limpas. Quando houver apenas a mixagem final, indique riscos de perda de transientes, vazamento de fala e distorção musical. Planeje uma verificação por cena antes de aceitar qualquer separação automática.

Em **modo somente leitura**, grave apenas relatórios. Não altere a sessão, separe fontes ou renderize áudio. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Reconstrução e validação

1. Duplique a sessão e preserve a referência. Reúna as faixas de música e efeitos sem os diálogos destinados à substituição. Confira envios auxiliares e retornos compartilhados. Preserve os efeitos presentes no canal central e examine todos os canais em busca de fala.
2. Se necessário, teste separação assistida por IA em cópias de trechos representativos. Compare a saída e o material removido com o original. Rejeite resultados com voz inteligível indevida, som metálico ou perda de eventos. Registre ferramenta, parâmetros e intervalos afetados.
3. Reponha passos, roupas, objetos e ambientes ausentes usando som direto limpo, Foley ou efeitos autorizados. Alinhe cada contato à imagem e ajuste perspectiva, panorama, reverberação e continuidade do fundo. Evite duplicar eventos já presentes nas faixas de efeitos.
4. Prepare versões estéreo, 5.1 ou 7.1 conforme a fonte e a entrega. Confira ordem, polaridade, canais traseiros e LFE quando aplicáveis. Identifique conversões de formato. Preserve a dinâmica aprovada e confira a redução para estéreo.
5. Escute a M&E inteira com imagem e revise os trechos sinalizados por canal. Verifique lacunas durante as falas, resíduos vocais, cortes de ambiência, artefatos e sincronismo. Compare com a referência em níveis equivalentes. Com diálogo isolado disponível, teste a recomposição sem duplicar os sons reconstruídos.
6. Exporte a M&E e as faixas independentes exigidas com início e duração comuns. Separe os elementos opcionais. Reimporte os arquivos e confira canais, duração, níveis e sincronismo. Mantenha pendentes os trechos sem cobertura ou com falas indevidas e registre quais verificações foram possíveis.

## Entrega

Entregue os arquivos de áudio solicitados, a planilha XLSX de eventos, canais e pendências e o relatório técnico em `.md` e `.pdf`, inclusive em revisão ou auditoria completa. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown em PDF com resumo, versão, evidências, severidade, ações e limites. Confira os arquivos e os IDs entre formatos. Informe falhas de geração.

### Exemplo

Ao silenciar a fala, desaparece o som de uma porta fechando. Recupere o impacto de outra tomada, alinhe-o ao contato visual e confira se a cauda da reverberação está livre de palavras.

## Skills relacionadas

- [audio-cleanup-and-mixing](../audio-cleanup-and-mixing/SKILL.md)
- [sound-design-and-original-scoring](../sound-design-and-original-scoring/SKILL.md)
- [video-localization-and-dubbing](../video-localization-and-dubbing/SKILL.md)
- [automated-dialogue-replacement](../automated-dialogue-replacement/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
