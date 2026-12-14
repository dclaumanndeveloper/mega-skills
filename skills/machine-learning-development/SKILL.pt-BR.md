---
name: machine-learning-development
description: Use when creating and training machine learning models, evaluating or improving existing models, or preparing model deployment and production monitoring. Use também para desenvolver, treinar, avaliar, implantar e monitorar modelos de machine learning.
---

# Desenvolvimento de modelos de machine learning

Entregue um pipeline reproduzível de dados, treinamento, avaliação e inferência. Para produção, inclua implantação gradual, critérios de reversão e monitoramento.

## 1. Definir a tarefa e detectar a stack

- Identifique a decisão ou previsão, unidade de análise, população alvo, instante de inferência e custo dos erros. Defina métricas e critérios de aceitação antes de selecionar modelos. Inclua limites de custo, latência e capacidade quando aplicáveis.
- Detecte linguagem, bibliotecas, pipelines, versões, armazenamento de artefatos e infraestrutura de inferência. Em projeto novo, use a biblioteca mais simples que atenda à tarefa e aos recursos disponíveis.
- Para um modelo existente, recupere a versão, os dados e métricas de referência e reproduza o comportamento em um ambiente comparável. Registre resultados que ficaram sem reprodução.

## 2. Preparar os dados

- Verifique procedência, permissões de uso, schema, qualidade, duplicatas, representatividade e cobertura dos rótulos. Proteja dados pessoais e preserve a rastreabilidade das versões sem incluir informações sensíveis nos artefatos.
- Separe treino, validação e teste conforme o uso real. Para previsão temporal, respeite a ordem cronológica e a janela necessária para os rótulos amadurecerem. Quando generalizar para entidades inéditas for parte do objetivo, mantenha essas entidades separadas. Em previsões recorrentes, represente o uso real e verifique dependência entre exemplos.
- Monte atributos com informações disponíveis no instante da previsão, incluindo atrasos de ingestão. Ajuste imputação, escala, vocabulário, seleção de atributos e reamostragem apenas no treino de cada divisão. Reserve o teste final até concluir seleção e ajustes.

## 3. Treinar e avaliar

- Comece com uma referência simples, como uma regra atual, previsão ingênua ou modelo linear. Ao melhorar um modelo existente, compare também com a versão em produção sob as mesmas condições.
- Registre versões dos dados, código, dependências, parâmetros, sementes e artefatos. Use a validação para escolher modelo, versões de atributos e limiares. Avalie o candidato final no conjunto reservado.
- Relate métricas adequadas à tarefa, custo dos erros e qualidade por coorte relevante. Inclua incerteza ou tamanho da amostra quando relevante. Faça análise de erros e verifique latência, consumo de recursos e consistência entre pré-processamento de treino e inferência.
- Entregue código, artefato versionado quando o treinamento for executado, avaliação e exemplo de inferência. Registre resultados efetivamente medidos e os passos ou dados que faltaram.

## 4. Implantar e monitorar

- Prepare o serviço ou execução em lote conforme o contrato do projeto. Valide schema, tipos, tratamento de dados ausentes, compatibilidade do artefato e paridade das previsões. Carregue apenas artefatos de procedência confiável.
- Teste em homologação. Em produção autorizada, use modo sombra, canário ou implantação gradual conforme a infraestrutura. Defina critérios de promoção e de reversão, preserve a versão anterior e verifique que pode restaurá-la.
- Monitore falhas, latência, volumes, qualidade das entradas e mudanças na distribuição dos atributos ou das previsões. Trate drift como sinal para investigação. Quando os rótulos amadurecerem, associe-os às previsões versionadas e meça a qualidade real no período e por coorte.
- Defina rotas de alerta e critérios de reavaliação ou retreinamento. Passe cada candidato pelo mesmo processo de avaliação antes da promoção.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para prever churn em 30 dias, gere atributos disponíveis até a data da previsão e use coortes cuja janela de 30 dias já terminou. Compare com a regra atual e o modelo implantado nas mesmas coortes. Enquanto os rótulos recentes estão pendentes, acompanhe falhas, latência e distribuição das previsões. Calcule o desempenho real assim que os resultados estiverem maduros.

## Skills relacionadas

- [text-classification-and-nlp-pipelines](../text-classification-and-nlp-pipelines/SKILL.md) para modelos e pipelines sobre texto.
- [ml-model-lifecycle-and-registry](../ml-model-lifecycle-and-registry/SKILL.md) para operar vários modelos ao longo do tempo.
- [llm-fine-tuning-and-evaluation](../llm-fine-tuning-and-evaluation/SKILL.md) para adaptar um modelo de linguagem com LoRA ou QLoRA e avaliar antes e depois.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
