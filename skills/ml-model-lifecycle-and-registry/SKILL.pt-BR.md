---
name: ml-model-lifecycle-and-registry
description: "Use when managing machine learning models across their lifecycle in production: model registry, versioning and lineage, promotion between environments, retraining policy, monitoring, rollback, and retirement. Use para gerenciar modelos de machine learning ao longo do ciclo de vida em produção: registro de modelos, versões e linhagem, promoção entre ambientes, política de retreino, monitoramento, reversão e aposentadoria."
---

# Ciclo de vida e registro de modelos de ML

Esta skill trata de **operar vários modelos ao longo do tempo**, depois que o primeiro já foi treinado. O desenvolvimento e a avaliação de um modelo ficam em [machine-learning-development](../machine-learning-development/SKILL.md), a melhoria de sistemas de IA em [ai-system-improvement](../ai-system-improvement/SKILL.md), a linhagem de dados em [data-lineage-catalog](../data-lineage-catalog/SKILL.md), prompts versionados em [prompt-versioning-and-release](../prompt-versioning-and-release/SKILL.md) e a governança em [ai-governance-and-risk-management](../ai-governance-and-risk-management/SKILL.md).

## Parte 1 — Leitura e planejamento

1. Inventarie os modelos em uso: finalidade, responsável, versão em produção, dados e código de treino, métricas de aceitação, consumidores, impacto do erro e onde a decisão do modelo é usada. Modelos sem dono ou sem registro são o primeiro risco.
2. Avalie a reprodutibilidade: é possível recriar o modelo atual a partir de código, dados e configuração versionados? Há semente, ambiente e dependências registrados? Onde ficam os artefatos e quem pode alterá-los?
3. Descreva como o modelo chega à produção hoje (manual, script, pipeline), quem aprova, quais verificações existem e como se volta à versão anterior.
4. Identifique os sinais de degradação disponíveis: qualidade das entradas, mudança na distribuição dos dados e das previsões, métricas de negócio e rótulos tardios, e a frequência com que o mundo muda para essa tarefa.

Em **modo somente leitura**, entregue os achados sobre o ciclo de vida dos modelos no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar o projeto.

## Parte 2 — Implementação e validação

1. Adote um registro de modelos com versão, artefato, métricas de avaliação, dados e código de origem, parâmetros, ambiente, estágio (experimento, homologação, produção, aposentado), responsável e a ficha do modelo (finalidade, limites, populações avaliadas e usos não indicados). Documente também cada conjunto de dados de treino e avaliação (data card): origem e coleta, período, composição e lacunas de representação, rótulos e como foram obtidos, licença e restrições de uso, e limitações conhecidas.
2. Torne a promoção um processo repetível: o modelo candidato só avança se superar o modelo atual em um conjunto de avaliação fixo e nos subgrupos relevantes, passar em testes de contrato de entrada e saída e de desempenho, e for aprovado por quem responde pelo risco. Registre quem aprovou e por quê.
3. Implante de forma gradual com modo sombra, canário ou teste A/B, mantendo a versão anterior pronta para voltar. Defina antes os critérios de reversão automática, como queda da métrica de negócio ou aumento de erros.
4. Defina a política de retreino: por calendário, por gatilho de degradação ou por chegada de novos dados rotulados. Reavalie o candidato contra o conjunto fixo antes de substituir, guarde os dados usados e evite laços de realimentação em que o modelo treina com as próprias decisões.
5. Monitore em produção a qualidade das entradas, a deriva das variáveis e das previsões, a latência, o custo e, quando os rótulos chegarem, a qualidade real, com alerta e dono. Compare por subgrupo, não só pela média.
6. Aposente modelos com data: avise consumidores, redirecione o tráfego, preserve artefatos e registros pelo prazo exigido e remova acessos. Revise o inventário a cada trimestre.

## Entrega

Entregue o inventário de modelos, o registro com ficha por modelo, o processo de promoção com critérios e aprovações, o plano de implantação e reversão, a política de retreino, os alertas de monitoramento e o procedimento de aposentadoria.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para um modelo de previsão de churn retreinado todo mês, registre cada versão com seus dados de origem, só promova se superar a versão atual em um conjunto fixo e nos segmentos relevantes, implante em modo sombra por uma semana e mantenha a versão anterior pronta para reversão.

## Skills relacionadas

- [machine-learning-development](../machine-learning-development/SKILL.md) para desenvolver e avaliar cada modelo.
- [data-lineage-catalog](../data-lineage-catalog/SKILL.md) para a linhagem dos dados de treino.
- [ai-governance-and-risk-management](../ai-governance-and-risk-management/SKILL.md) para aprovação e risco de modelos.
- [prompt-versioning-and-release](../prompt-versioning-and-release/SKILL.md) para o ciclo de vida equivalente em prompts.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
