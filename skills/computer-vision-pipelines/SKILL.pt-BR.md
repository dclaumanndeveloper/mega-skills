---
name: computer-vision-pipelines
description: "Use when building or reviewing computer vision pipelines for image and video classification, detection, or segmentation: data, labeling, training, evaluation, deployment, and privacy. Use para construir ou revisar pipelines de visão computacional para classificação, detecção ou segmentação de imagens e vídeo: dados, rotulagem, treino, avaliação, implantação e privacidade."
---

# Pipelines de visão computacional

Esta skill trata de **modelos que interpretam imagens e vídeo**. A extração de campos de documentos fica em [document-extraction-and-validation](../document-extraction-and-validation/SKILL.md), a qualidade de rótulos em [annotation-and-label-quality](../annotation-and-label-quality/SKILL.md), o ciclo geral de modelos em [machine-learning-development](../machine-learning-development/SKILL.md), a edição de imagens em [image-production-and-editing](../image-production-and-editing/SKILL.md) e a proteção de pessoas em vídeos em [video-privacy-and-redaction](../video-privacy-and-redaction/SKILL.md).

## Parte 1 — Leitura e planejamento

1. Defina a tarefa (classificar, detectar objetos, segmentar, contar, medir), a decisão que ela apoia, o custo de cada tipo de erro, a latência, o hardware (nuvem, borda, celular) e a precisão exigida. Verifique se uma regra simples, um serviço pronto ou um modelo pré-treinado resolve antes de treinar um modelo próprio.
2. Levante os dados reais: condições de captura (luz, ângulo, resolução, câmera, ruído), variação entre locais e épocas, classes raras, e dados pessoais, como rostos e placas. Obtenha base legal e consentimento e minimize o que é guardado.
3. Planeje a rotulagem com guia, exemplos e concordância entre anotadores conforme [annotation-and-label-quality](../annotation-and-label-quality/SKILL.md), com formato adequado à tarefa (caixas, máscaras, classes).
4. Planeje a avaliação com divisão sem vazamento (separar por cena, local ou dia, não por quadro), métricas por classe (precisão, revocação, mAP para detecção, IoU para segmentação) e um conjunto de casos difíceis, incluindo condições adversas.

Em **modo somente leitura**, entregue os achados sobre um pipeline existente no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar o projeto.

## Parte 2 — Implementação e validação

1. Comece com um modelo pré-treinado e ajuste fino em seus dados, usando aumento de dados que reflita variações reais (luz, rotação, desfoque) e sem alterar o significado do rótulo.
2. Avalie por classe e por condição de captura, analise os erros em imagens, corrija rótulos e dados, e reavalie no conjunto de teste ao final. Meça o desempenho em um subgrupo e em ambientes diferentes do treino.
3. Otimize para o ambiente de execução (quantização, tamanho de entrada, lotes) medindo precisão e latência juntas, e teste em dispositivos reais com a câmera real.
4. Implante com versionamento do modelo e do pré-processamento, limiar de confiança configurável, caminho de revisão humana para casos incertos e reversão para a versão anterior.
5. Proteja a privacidade: processar na borda quando possível, borrar ou descartar rostos e placas que não são necessários, definir retenção e controlar o acesso às imagens.
6. Monitore em produção: distribuição das previsões e da confiança, mudanças de câmera ou de iluminação, amostras revisadas por pessoas e retreino programado.

## Entrega

Entregue a tarefa e as métricas, a descrição dos dados e das condições, a avaliação por classe e por condição, o modelo versionado com o pré-processamento, os limiares e o fluxo de revisão, o plano de privacidade e de monitoramento e as limitações.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para detectar capacetes ausentes em câmeras de obra, ajuste um detector pré-treinado com imagens de várias obras e horários, divida os dados por obra, avalie a revocação com luz fraca, borre rostos fora da detecção e envie à revisão humana os casos de baixa confiança.

## Skills relacionadas

- [annotation-and-label-quality](../annotation-and-label-quality/SKILL.md) para o guia de anotação e a concordância entre anotadores.
- [machine-learning-development](../machine-learning-development/SKILL.md) para treino, implantação e monitoramento.
- [video-privacy-and-redaction](../video-privacy-and-redaction/SKILL.md) para proteger pessoas em imagens e vídeos.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
