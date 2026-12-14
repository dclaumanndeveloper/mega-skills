---
name: llm-routing-and-fallback
description: "Use when routing LLM requests across models or adding fallback across providers. Use ao selecionar modelos de um provedor ou configurar fallback entre provedores."
---

# Roteamento de modelos e fallback entre provedores

## Parte 1 — Leitura e planejamento

1. Mapeie os fluxos, os modelos e as integrações existentes. Para cada fluxo, registre requisitos de qualidade, latência, orçamento, tamanho de contexto, modalidades, streaming, chamada de ferramentas e saída estruturada.
2. Defina os destinos elegíveis por fluxo, incluindo requisitos de região, retenção e tratamento de dados. Compare versões de modelos com cenários representativos e registre quais sequências de fallback preservam os contratos da aplicação.
3. Classifique falhas recuperáveis, como indisponibilidade transitória e certos limites de requisições. Defina o prazo total, o orçamento máximo de tentativas e o comportamento após saída parcial ou efeito externo incerto. Em pedidos de diagnóstico, entregue a matriz de roteamento e os critérios de aceite.

## Parte 2 — Implementação e testes

1. Reutilize o gateway ou SDK adotado. Aplique os critérios de elegibilidade antes da seleção. Dentro do mesmo provedor, escolha o modelo conforme as capacidades e métricas do fluxo. Entre provedores, adapte diferenças de mensagens, eventos de streaming e chamadas de ferramentas e valide o resultado pelo contrato da aplicação.
2. Acione fallback apenas nas falhas previstas pela política. Respeite prazos, limites de tentativas e intervalos indicados pelo provedor. Trate erros de autenticação, entradas inválidas, recusas de segurança e destinos fora da política como encerramento da tentativa, sem desviar para contornar o controle.
3. Quando houver streaming já entregue, preserve o estado visível e sinalize interrupção ou reinício explícito ao cliente. Para agentes, persista o progresso e deduplique efeitos externos. Reconcilie execuções de resultado incerto antes de repetir uma ação com efeito.
4. Registre rota escolhida, modelo efetivo, motivo da troca, tentativas, latência e uso. Teste roteamento entre modelos, fallback entre provedores, timeout, limite de requisições, incompatibilidade de resposta, restrições de dados e deduplicação de ações.
5. Entregue a política, a configuração, os resultados por cenário e as limitações. Documente como desativar uma rota e restaurar a configuração anterior.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para reduzir custo, envie perguntas simples a um modelo menor, deixe as complexas para o maior e, se um provedor falhar, use um segundo provedor, comparando a qualidade em um conjunto de avaliação.

## Referência e skills relacionadas

- [Vercel AI Gateway](https://vercel.com/docs/ai-gateway) para roteamento e fallback de modelos.
- [local-llm-inference](../local-llm-inference/SKILL.md) para dimensionar e testar a inferência local.
- [llm-observability-and-cost-control](../llm-observability-and-cost-control/SKILL.md) para métricas e contabilização de tentativas.
- [agent-evaluation-and-regression](../agent-evaluation-and-regression/SKILL.md) para validar qualidade e compatibilidade.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
