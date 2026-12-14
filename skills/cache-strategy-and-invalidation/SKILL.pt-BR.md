---
name: cache-strategy-and-invalidation
description: Use when auditing, designing, implementing, or testing browser, CDN, or backend caching and invalidation. Use também para auditar, projetar ou implementar cache e invalidação no navegador, CDN ou backend.
---

# Estratégia de cache e invalidação

Audite o comportamento atual e implemente a estratégia dentro do escopo solicitado. Preserve a correção das respostas e o isolamento de dados.

**Modo de execução:** em pedidos de revisão ou auditoria, permaneça em modo somente leitura (sem editar arquivos, alterar CI, fazer deploy ou executar mudanças no ambiente) e entregue apenas diagnóstico e plano priorizado. Avance para modo implementação somente quando o pedido autorizar alterações explicitamente.

## 1. Auditar e recomendar

- Identifique origem dos dados, camadas de cache, consumidores, regras de autorização e operações de escrita. Registre as chaves, TTLs, cabeçalhos e comportamento observado por camada.
- Meça latência em cache frio e quente, taxa de acertos, erros, carga na origem e custo. Identifique quais respostas podem ser compartilhadas e quanto tempo de desatualização é aceitável por operação.
- Proponha a camada, chave, política de expiração e mecanismo de invalidação. Registre os impactos esperados, as condições de falha e como reverter a configuração.

## 2. Implementar

- Reutilize as ferramentas do projeto. No navegador e na CDN, configure as diretivas HTTP, validadores e dimensões de variação que o provedor realmente respeita. Use `private` para impedir armazenamento em caches compartilhados e `no-store` quando a resposta não puder ser armazenada. Confira regras do proxy, respostas autenticadas e cookies.
- No backend, inclua na chave todas as dimensões que alteram a resposta, como tenant, parâmetros normalizados, idioma e versão. Aplique autorização no fluxo de leitura. Se o isolamento não puder ser comprovado, mantenha a resposta fora do cache compartilhado.
- Invalide após a confirmação da escrita e trate reentregas, atrasos e leituras concorrentes que possam repopular um valor antigo. Use chaves versionadas ou proteção equivalente quando a consistência exigir. Defina TTL como limite adicional de desatualização. Teste falhas parciais e retomada da invalidação.
- Limite recomputações concorrentes e proteção da origem durante falhas do cache. Sirva conteúdo desatualizado somente nas operações em que isso for aceitável. Planeje a reversão preservando capacidade na origem.

## 3. Testar e entregar

- Verifique miss, hit, expiração, alteração na origem e convergência em cada camada. Teste com usuários ou tenants distintos, cache aquecido pela primeira identidade e requisições subsequentes pelas demais. Use dados de teste e confira o estado real da CDN quando houver acesso.
- Teste escritas concorrentes, atraso ou perda de invalidação e indisponibilidade do cache. Compare a mesma carga antes e depois, incluindo p95, taxa de acertos, carga na origem e tempo de propagação da invalidação.
- Entregue diagnóstico, estratégia, mudanças, procedimento de reversão e pendências por ambiente, reportando os achados no esquema mínimo `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Execute purgas de produção dentro do escopo autorizado e registre os alvos.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Ao atualizar um preço, confirme a gravação e invalide o produto e as listagens afetadas. Verifique o preço exibido com o cache aquecido e teste a falha de uma invalidação. Quando o preço depender da conta, confira o isolamento entre contas e valide o valor definitivo no servidor antes de concluir o pedido.

## Skills relacionadas

- [offline-first-and-data-sync](../offline-first-and-data-sync/SKILL.md) para sincronizar dados com uso offline.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
