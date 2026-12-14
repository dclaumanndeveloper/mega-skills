---
name: ai-progressive-delivery
description: "Use when rolling out changes to AI models, prompts, retrieval, or agent tools across production cohorts. Use em entregas progressivas de funcionalidades de IA com comparação entre versões e reversão."
---

# Entrega progressiva de funcionalidades de IA

## Parte 1 — Leitura e planejamento

1. Inventarie a versão estável e a candidata. Registre as versões efetivas de modelo, prompt, ferramentas, permissões, índice, políticas e dependências. Mapeie compatibilidade com sessões, filas, caches, esquemas e dados persistidos. Para ações externas, identifique efeitos que podem ser interrompidos, revertidos ou compensados e quem decide cada intervenção.
2. Defina uma referência simultânea e um piloto representativo. Escolha a unidade de alocação e mantenha a atribuição estável por sessão ou conta quando houver estado compartilhado. Defina segmentos relevantes, volume e janela mínimos e os limites de qualidade, segurança, latência e custo. Inclua regras explícitas para ampliar, manter, pausar ou reverter e um responsável por cada decisão. Uma violação de autorização ou exposição de dados pode exigir pausa imediata independentemente das médias.
3. Planeje a reversão da configuração completa para uma versão estável compatível. Se o estado novo não puder ser lido pela versão anterior, defina modo degradado ou uma versão de recuperação. Defina um bloqueio de execução que alcance sessões existentes e tarefas já reservadas por executores. Planeje o tratamento de tarefas na fila e em andamento e como confirmar o estado de ações externas antes de repetir ou compensar uma operação.

## Parte 2 — Implementação e validação

1. Versione a configuração efetiva e use a infraestrutura de flags ou roteamento do projeto. Avalie a candidata offline com cenários reproduzíveis. Quando usar tráfego espelhado, desative efeitos externos e restrinja o uso de dados conforme as permissões do projeto. Instrumente volume, erros, qualidade, segurança, latência e custo separadamente por versão e segmento. Registre fallback, incluindo a versão que respondeu.
2. Ensaie pausa e reversão em teste com sessões antigas e novas, caches, filas e dependências. Confirme que a versão estável recebe novas solicitações e que o roteamento e a autorização funcionam durante a transição. Para ações com efeito externo, use chaves de idempotência quando aplicável, conserve referências para conciliação e mantenha pendentes as operações cujo resultado ainda seja incerto.
3. Quando a implantação estiver autorizada, inicie a exposição limitada. Compare a candidata e a referência sob condições equivalentes, considerando composição do tráfego, eventos raros e atraso das métricas. Confirme volume efetivo em cada segmento e sinais de observabilidade antes de ampliar. Com dados insuficientes ou telemetria degradada, mantenha a exposição ou pause conforme o plano.
4. Se um limite de reversão for atingido, interrompa novas admissões da candidata e aplique o plano para sessões, filas e operações em andamento. Revalide a autorização vigente no momento de iniciar a ação, inclusive por executores com tarefas reservadas antes da pausa. Mantenha suspensas sessões e tarefas incompatíveis. Verifique a versão efetiva após a reversão, teste o grupo afetado, confirme que novas ações da candidata cessaram e concilie efeitos já iniciados. Registre a decisão, evidências e pendências antes de retomar ou ampliar.

Reutilize `prompt-versioning-and-release`, `agent-evaluation-and-regression`, `llm-observability-and-cost-control` e `release-readiness-review` conforme o escopo. Entregue o plano de exposição, as comparações, o resultado do ensaio de reversão e o estado atual da implantação.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Ao trocar o modelo de um assistente, libere para uma pequena parcela dos usuários, compare qualidade, custo e erros com a versão atual e defina o critério de reversão antes de ampliar.
