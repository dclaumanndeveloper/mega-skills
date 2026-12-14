---
name: video-privacy-and-redaction
description: "Use when auditing or redacting sensitive information from video images, audio, captions, and metadata before sharing. Use ao revisar e proteger dados em vídeos."
---

# Anonimização e proteção de dados em vídeos

## Parte 1 — Leitura e diagnóstico

1. Identifique a versão de origem, o público e os formatos de entrega. Confirme quais informações podem ser divulgadas e quais exigem ocultação ou remoção.
2. Revise imagem, áudio, legendas, trilhas alternativas e metadados. Mapeie rostos, placas, dados de clientes, nomes falados, notificações, reflexos e textos breves. Registre os intervalos e as categorias sem copiar os dados sensíveis para o relatório.
3. Defina a proteção por ocorrência e o critério de aceite da exportação. Em pedidos de auditoria, entregue a lista de ocorrências com marcações de tempo e as correções propostas.

Em **modo somente leitura**, entregue dados pessoais no vídeo, no áudio, nas legendas e nos metadados no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar o projeto.

## Parte 2 — Edição e validação

1. Trabalhe em uma cópia com acesso restrito. Na imagem, use recorte, substituição ou cobertura opaca para dados que precisam ficar ilegíveis. Para objetos em movimento, acompanhe a posição e confira entradas, saídas, oclusões e cortes quadro a quadro.
2. No áudio, silencie ou substitua os intervalos e confira todos os canais e faixas alternativas. Atualize legendas e transcrições para refletir a versão tratada. Remova metadados, miniaturas e anexos desnecessários conforme o formato.
3. Gere um arquivo de entrega com as proteções incorporadas à imagem e ao áudio. Inspecione as trilhas, metadados e arquivos auxiliares exportados. Reproduza a versão final e revise os intervalos marcados e os quadros adjacentes para detectar reaparições breves.
4. Confira separadamente as versões por canal, inclusive recortes e legendas alternativas. Entregue os arquivos tratados e o relatório de verificação sem reproduzir informações protegidas. Registre riscos de identificação que persistam pelo contexto.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Antes de compartilhar uma gravação de tela, localize dados de clientes na imagem, no áudio, nas legendas e nos metadados, borre ou remova-os e confira o arquivo final, inclusive as versões por canal.

## Skills relacionadas

- [professional-video-editing](../professional-video-editing/SKILL.md) para edição e montagem.
- [audio-transcription-and-validation](../audio-transcription-and-validation/SKILL.md) para conferir legendas e transcrições.
- [video-quality-control-and-export](../video-quality-control-and-export/SKILL.md) para inspecionar os arquivos finais.
- [computer-vision-pipelines](../computer-vision-pipelines/SKILL.md) para detecção de pessoas e objetos em imagens.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
