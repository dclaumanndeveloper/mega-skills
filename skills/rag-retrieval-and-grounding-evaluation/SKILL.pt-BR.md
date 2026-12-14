---
name: rag-retrieval-and-grounding-evaluation
description: "Use when evaluating RAG retrieval, answer grounding, citation accuracy, or abstention with an offline benchmark. Use para avaliar recuperação, fundamentação, citações ou abstenção em RAG com uma suíte reproduzível."
---

# Avaliação de recuperação e fundamentação em RAG

## Parte 1 — Leitura e planejamento

1. Versione o corpus, as consultas, o contexto de acesso e os trechos esperados. Inclua perguntas respondíveis, ambíguas, sem suporte e com fontes restritas. Separe os casos de avaliação dos usados para ajustes. Defina métricas e limites por grupo.
2. Antes de alterar o pipeline, registre a referência de recuperação, resposta, citação e abstenção. Em modo somente leitura, entregue o plano de avaliação e as lacunas.

## Parte 2 — Implementação e validação

1. Registre trechos autorizados ranqueados com identificadores de documento e trecho. Meça revocação em K e qualidade do ranqueamento quando houver graus de relevância. Verifique o filtro de acesso antes de enviar evidências ao gerador.
2. Compare afirmações com os trechos recuperados e confirme que cada citação identifica o conteúdo que a sustenta. Teste com evidência esperada ausente ou material irrelevante. Meça separadamente abstenção correta e recusa indevida. Calibre julgamentos automáticos por amostra revisada por pessoas.
3. Compare referência e candidata com o mesmo corpus, contexto de acesso, casos e métricas. Use trechos relevantes conhecidos como controle para distinguir falhas de recuperação e geração. Entregue casos versionados, resultados por etapa, critérios de regressão e lacunas.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Compare duas configurações de fragmentação nas mesmas perguntas e verifique se cada erro veio de evidência ausente ou de uma afirmação sem apoio nos trechos recuperados.

- [agent-evaluation-and-regression](../agent-evaluation-and-regression/SKILL.md)

Em instalação parcial, use verificações equivalentes e registre as pendências.
