---
name: ai-provider-migration
description: "Use when switching AI providers or moving provider-dependent sessions, tool calls, embeddings, or retrieval indexes. Use ao planejar ou executar uma migração entre provedores de IA."
---

# Portabilidade e migração entre provedores de IA

## Parte 1 — Leitura e planejamento

1. Inventarie modelos, endpoints, regiões, credenciais, versões de SDK, prompts, limites de contexto, streaming, formatos estruturados, chamadas de ferramentas e dependências de identificadores do provedor. Inclua sessões, arquivos, trabalhos assíncronos, embeddings, índices, caches e telemetria.
2. Compare origem e destino em uma matriz de capacidades, qualidade, latência, limites e custo por operação representativa. Confirme os requisitos de região, retenção, registro e uso de dados para inferência, embeddings e recursos auxiliares. Só envie ao destino dados autorizados para a finalidade e região, inclusive em espelhamento, fallback, novas tentativas, reindexação, telemetria, suporte e testes.
3. Defina como tratar sessões abertas, ferramentas em execução, tarefas na fila e dados persistidos. Identifique quais fluxos podem ser reconstruídos a partir do estado da aplicação e quais precisam terminar no provedor original ou oferecer uma sessão nova ao usuário. Defina métricas de aceitação, plano de corte, janela de reversão e critérios para desativar a origem.

## Parte 2 — Implementação e validação

1. Reutilize a interface atual da aplicação quando possível. Adapte mensagens, streaming, saídas estruturadas, erros, limites e chamadas de ferramentas conforme a capacidade de cada provedor. Faça testes de contrato para sucesso, cancelamento, stream interrompido, erro de formato, limite de taxa e fallback. Registre o provedor, a região e a versão efetivamente usados sem expor dados sensíveis.
2. Mantenha sessões e trabalhos em andamento vinculados à origem enquanto ela for autorizada e compatível. Quando transferir uma sessão, reconstrua apenas o estado autorizado no formato da aplicação e crie novos identificadores no destino. Mantenha uma única rota de execução para cada operação com efeito externo, inclusive durante testes espelhados. Concilie ferramentas com efeitos externos pelo identificador da operação e pelo estado no serviço de destino antes de repetir. Mantenha resultados incertos em revisão.
3. Para RAG, se o modelo de embeddings ou a representação mudar, construa um índice paralelo a partir das fontes autorizadas. Isole o espaço vetorial por configuração e valide dimensões, permissões, atualizações e exclusões durante a carga. Compare cobertura, qualidade da recuperação, latência e citações em consultas representativas. Altere em conjunto o modelo de embeddings das consultas e o índice consultado, preservando um par compatível para reversão até o fim da janela acordada. Mantenha as exclusões e permissões vigentes também no índice usado para reverter.
4. Execute avaliações reproduzíveis com dados sintéticos ou autorizados nos dois provedores. Compare os fluxos críticos por coorte e caso de uso. Use `ai-progressive-delivery` para direcionar tráfego em etapas e `llm-routing-and-fallback` quando houver múltiplos destinos. Antes de ampliar, ensaie voltar ao conjunto compatível de modelo, sessão, ferramentas e recuperação. Se a origem estiver indisponível ou fora da política, teste um modo de recuperação autorizado.
5. Ao concluir a janela acordada, confirme sessões, filas e índices remanescentes e execute a desativação autorizada. Revogue credenciais antigas que não tenham uso, revise pendências de retenção e registre dependências ainda ativas.

Entregue a matriz de compatibilidade, o plano de migração e reversão, as mudanças de integração, os resultados dos testes e as pendências por ambiente ou fluxo.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para migrar de um provedor de modelos a outro, compare as respostas em um conjunto de avaliação, adapte chamadas de ferramentas e embeddings, reindexe se os vetores mudarem e mantenha o provedor antigo para reversão.
