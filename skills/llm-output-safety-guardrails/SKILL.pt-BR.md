---
name: llm-output-safety-guardrails
description: "Use when adding or auditing input and output safeguards for LLM applications, including personal data in prompts, disallowed content, refusal behavior, and per-tenant policy. Use para projetar e validar proteções de entrada e saída em aplicações com LLM: dados pessoais em prompts, conteúdo proibido, recusas e políticas por tenant."
---

# Proteções de entrada e saída em aplicações com LLM

Esta skill trata do **conteúdo** que entra e sai do modelo. Injeção de prompt e autorização de ferramentas ficam em `../agent-prompt-injection-defense/SKILL.md` e formatos de resposta em `../llm-structured-outputs-and-tool-contracts/SKILL.md`.

## Parte 1 — Leitura e diagnóstico

1. Mapeie o fluxo completo: entradas do usuário, contexto recuperado, memória, chamada ao modelo, pós-processamento, streaming, cache e destino da resposta. Registre onde há dados pessoais, segredos e conteúdo de outros tenants, e quais provedores recebem cada dado.
2. Defina com os responsáveis a política do produto: categorias de conteúdo proibido ou restrito, público-alvo, idiomas, comportamento de recusa, exceções legítimas (por exemplo, conteúdo médico informativo) e diferenças por tenant ou plano. Registre quem aprova mudanças na política.
3. Inspecione os controles existentes: filtros antes e depois do modelo, redação de dados pessoais, limites de tamanho, mensagens de recusa, registro de decisões e revisão humana. Identifique caminhos que contornam os filtros, como streaming, respostas em cache, ferramentas, fallback para outro modelo e saídas renderizadas como HTML ou Markdown.

Em **modo somente leitura**, entregue a matriz `ponto do fluxo | risco | controle existente | lacuna` e registre os achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Aplique os controles em camadas e fora do modelo, no código da aplicação. Minimize e redija dados pessoais antes de enviá-los ao provedor, classifique a entrada e a saída com regras e classificadores, e trate o classificador como sinal sujeito a erro, com decisão final e ação por política.
2. Aplique a verificação da saída antes de entregá-la, inclusive em streaming, com buffer ou cortes seguros. Garanta que respostas em cache e do fallback passam pelo mesmo filtro e que a saída é codificada para o contexto de exibição.
3. Projete a recusa e a degradação: mensagem útil e não reveladora, alternativa segura quando houver e escalonamento para revisão humana nos casos de alto risco. Registre decisões com categoria, versão da política e identificador da solicitação, sem guardar o conteúdo sensível além do necessário.
4. Avalie com um conjunto versionado e sintético, que inclua casos proibidos, casos legítimos próximos da fronteira, idiomas diferentes e entradas adversariais. Meça separadamente o conteúdo proibido bloqueado e o conteúdo legítimo recusado indevidamente, por categoria e por tenant, e use `../agent-evaluation-and-regression/SKILL.md` para repetir a avaliação quando o modelo, o prompt ou a política mudar.
5. Implante em etapas com `../ai-progressive-delivery/SKILL.md`, com modo de observação antes do bloqueio e reversão definida. Monitore recusas indevidas, bloqueios, latência, custo e reclamações. Encaminhe incidentes a `../ai-incident-response/SKILL.md`.

## Entrega

Entregue a política versionada, os controles e seus pontos de aplicação, o conjunto de avaliação, as métricas de bloqueio e de recusa indevida e o plano de implantação e reversão. Registre categorias, idiomas e caminhos ainda não cobertos. Esta skill não substitui a decisão do responsável jurídico ou de conformidade sobre a política.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Em um assistente de atendimento, redija CPFs e e-mails antes de enviar o prompt ao provedor, verifique a resposta antes de exibi-la e use a mesma verificação nas respostas em cache. Compare, em um conjunto sintético, os bloqueios corretos e as recusas indevidas antes de ativar o bloqueio.

## Skills relacionadas

- [ai-governance-and-risk-management](../ai-governance-and-risk-management/SKILL.md) para classificação de risco, documentação e supervisão humana.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
