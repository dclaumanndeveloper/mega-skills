---
name: llm-fine-tuning-and-evaluation
description: "Use when adapting a language model with fine-tuning: deciding whether to fine-tune, building the training dataset, running LoRA or QLoRA, and proving the result with a before-and-after evaluation (e.g. fine-tune Llama or Mistral, train on my own data, LoRA adapter, model forgot what it knew). Use para adaptar um modelo de linguagem com fine-tuning: decidir se vale a pena, montar o dataset, rodar LoRA ou QLoRA e provar o resultado com avaliação antes e depois (p. ex.: ajustar Llama ou Mistral, treinar com meus dados, adaptador LoRA, o modelo esqueceu o que sabia)."
---

# Fine-tuning e avaliação de LLMs

Esta skill trata de **adaptar os pesos de um modelo de linguagem**. Use [machine-learning-development](../machine-learning-development/SKILL.md) para modelos clássicos, [prompt-versioning-and-release](../prompt-versioning-and-release/SKILL.md) para mudanças só de prompt, [rag-and-grounded-answers](../rag-and-grounded-answers/SKILL.md) quando falta conhecimento ao modelo e [agent-evaluation-and-regression](../agent-evaluation-and-regression/SKILL.md) para o comportamento de agentes.

## Parte 1 — Leitura e planejamento

1. Defina o comportamento desejado (formato, tom, habilidade de domínio, uso de ferramentas, classificação) e um critério de aceite mensurável. Confirme que prompts melhores, exemplos no prompt, saídas estruturadas ou recuperação de documentos ainda não o atendem. Faça fine-tuning para mudar comportamento ou estilo, não para acrescentar fatos que mudam com frequência.
2. Registre o modelo base, sua licença e usos permitidos, tamanho, janela de contexto e hardware ou orçamento. Escolha o método: fine-tuning completo, LoRA, QLoRA (adaptador LoRA sobre base quantizada) quando a memória é limitada, ou fine-tuning gerenciado de um provedor. Consulte a documentação atual da biblioteca de treino.
3. Audite os dados: origem, direitos de uso, dados pessoais, duplicatas, ruído nos rótulos e cobertura de pedidos reais e casos extremos. Remova segredos e dados pessoais antes do treino e registre quem aprovou os dados.
4. Monte a avaliação antes de treinar: um conjunto separado que nunca entra no treino, métricas da tarefa, um conjunto de regressão com habilidades gerais e comportamento de segurança que o modelo deve manter e uma linha de base do modelo original com o melhor prompt. Impeça que dados de avaliação vazem para o treino com verificação de duplicatas exatas e aproximadas.
5. Estime o custo de preparar dados, treinar, avaliar e servir. Defina o limite de sucesso e o plano de reversão antes da primeira execução.

Em **modo somente leitura**, entregue a avaliação no esquema `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada` e não inicie o treino.

## Parte 2 — Implementação e validação

1. Formate os exemplos com o template de chat ou instrução do modelo base e treine apenas sobre os tokens da resposta do assistente. Separe os dados por fonte, usuário ou tempo para evitar vazamento e versione o dataset.
2. Comece com uma execução pequena sobre uma amostra para confirmar que a perda cai, que o template está correto e que as saídas fazem sentido. Depois treine com semente fixa e registre hiperparâmetros (taxa de aprendizado, épocas, tamanho do lote, rank e alpha do LoRA, dropout, módulos-alvo, quantização), código, versões das bibliotecas e hardware.
3. Acompanhe a perda de treino e de validação. Interrompa cedo se houver sobreajuste e prefira menos épocas e taxa de aprendizado menor quando o modelo decorar exemplos ou piorar.
4. Avalie o modelo base, o base com o melhor prompt e o ajustado no mesmo conjunto separado, com as mesmas configurações de decodificação. Reporte métricas da tarefa com tamanho da amostra e incerteza, qualidade por coorte e revisão manual das falhas. Use um juiz baseado em modelo somente depois de calibrá-lo com rótulos humanos.
5. Rode o conjunto de regressão para detectar habilidades esquecidas, novas recusas ou comportamento inseguro, mudança de formato e respostas mais longas ou lentas. Compare latência e custo com o modelo base.
6. Guarde o adaptador ou os pesos mesclados com a versão do dataset e o relatório de avaliação em um registro. Libere aos poucos como em [ai-progressive-delivery](../ai-progressive-delivery/SKILL.md) e mantenha o modelo anterior pronto.

## Entrega

Entregue a decisão de fazer fine-tuning com as alternativas testadas, a descrição e a auditoria do dataset, a configuração de treino, as tabelas de avaliação antes e depois, os resultados de regressão, a comparação de custo e latência e o plano de liberação e reversão.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para um assistente de suporte responder em um formato JSON fixo, teste primeiro saídas estruturadas com o modelo base. Se 8% das respostas ainda falharem, treine um adaptador LoRA com 2.000 exemplos revisados, separe 300 para avaliação e promova o modelo somente se a taxa de JSON válido e a qualidade das respostas superarem a linha de base sem regressão no conjunto de habilidades gerais.

## Skills relacionadas

- [machine-learning-development](../machine-learning-development/SKILL.md) para divisão de dados, disciplina de treino e monitoramento.
- [ml-model-lifecycle-and-registry](../ml-model-lifecycle-and-registry/SKILL.md) para registrar, promover e aposentar o adaptador.
- [agent-evaluation-and-regression](../agent-evaluation-and-regression/SKILL.md) para conjuntos de avaliação e bloqueios de regressão.
- [annotation-and-label-quality](../annotation-and-label-quality/SKILL.md) para rotular e revisar exemplos de treino.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
