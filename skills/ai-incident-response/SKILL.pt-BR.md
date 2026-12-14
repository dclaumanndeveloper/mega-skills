---
name: ai-incident-response
description: "Use when an AI application in production has unsafe or incorrect outputs, suspected data exposure, unintended tool actions, or unexpected cost spikes. Use na resposta a incidentes em aplicações de IA."
---

# Resposta a incidentes em aplicações de IA

## Parte 1 — Leitura e diagnóstico

1. Acione o responsável e siga a coordenação de `incident-response`. Registre em UTC o primeiro e o último sinal conhecido, a severidade, os usuários ou organizações possivelmente afetados e o impacto confirmado. Distinga fatos de hipóteses. Encaminhe suspeitas de exposição à equipe responsável por segurança e privacidade pelo canal autorizado.
2. Correlacione identificadores e horários de solicitações, conversas, versões do modelo, prompt, política, índice, cache, fallback, ferramentas e tarefas. Compare com a última configuração conhecida como estável. Em picos de custo, verifique volume, tokens, repetições, chamadas de ferramentas e filas por versão ou grupo. Em suspeita de acesso indevido, diferencie dados consultados, enviados a um provedor, exibidos e gravados.
3. Preserve as evidências originais em local restrito e retenha referências no registro do incidente. Use amostras minimizadas ou sintéticas para análise e testes. Evite copiar prompts, segredos ou dados de clientes para canais amplos. Registre lacunas de telemetria e mantenha como indeterminado o que ainda não puder ser confirmado. Sinais de dano em andamento justificam contenção autorizada em paralelo à investigação.

## Parte 2 — Implementação e validação

1. Contenha o fluxo afetado com o controle autorizado mais específico que interrompa o impacto, como bloquear uma ferramenta, isolar uma fonte de dados, limitar tráfego e gasto ou reverter para uma configuração estável compatível. Verifique se o bloqueio cobre sessões abertas, tarefas reservadas, processos antigos, rotas de fallback, respostas em cache e transmissões em andamento. Quando uma ferramenta puder alterar estado, aplique o bloqueio no ponto de execução para alcançar tarefas já reservadas. Se houver risco entre organizações e o alcance ainda for desconhecido, suspenda o recurso compartilhado até confirmar o isolamento.
2. Concilie chamadas com efeito externo usando o identificador da operação e o estado registrado no sistema de destino. Distinga ações bloqueadas, concluídas e indeterminadas. Mantenha operações indeterminadas em revisão antes de repetir ou compensar. Preserve a evidência antes de invalidar caches ou remover dados derivados. Execute correções, compensações ou comunicações somente dentro da autorização aplicável.
3. Verifique a correção em teste com dados sintéticos. Cubra a permissão de cada grupo afetado, o resultado esperado, as sessões antigas e a fila. Confira o estado das ações no destino e a normalização dos indicadores pertinentes, como erros, custo e uso de ferramentas. Se a telemetria ou a evidência de isolamento for insuficiente, mantenha a contenção e registre o que falta verificar.
4. Use `ai-progressive-delivery` para restaurar o tráfego em etapas, com critérios de interrupção e acompanhamento por versão e grupo. Registre a decisão de recuperação, o impacto residual e as ações de acompanhamento. Adicione casos a `agent-evaluation-and-regression` quando houver um cenário reproduzível.

Entregue a linha do tempo, o alcance confirmado e estimado, as ações tomadas, as evidências de recuperação e as pendências com responsáveis.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Quando um assistente passa a expor trechos de documentos de outro cliente, contenha desativando a fonte afetada, preserve os registros, identifique a causa na camada de recuperação e confirme a correção com consultas de teste antes de reabrir.

## Skills relacionadas

- [ai-governance-and-risk-management](../ai-governance-and-risk-management/SKILL.md) para critérios de desligamento e revisão após incidentes.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
