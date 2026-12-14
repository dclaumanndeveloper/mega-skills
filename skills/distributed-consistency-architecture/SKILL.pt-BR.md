---
name: distributed-consistency-architecture
description: "Use when designing distributed consistency guarantees across replicas, services and caches, including read-your-writes, monotonic reads and causal ordering. Use para projetar consistência distribuída, leituras monotônicas, visibilidade após escrita e limites de defasagem."
---

# Consistência distribuída

## Parte 1 — Leitura e diagnóstico

1. Siga uma escrita confirmada até a leitura do usuário. Mapeie a fonte de verdade, réplicas, caches, projeções, regiões, mecanismos de invalidação e versões observáveis em cada etapa.
2. Monte uma matriz por operação com escopo (chave, sessão ou conjunto de dados), garantia, defasagem tolerada, latência máxima e resposta quando a garantia falhar. Diferencie ler a própria escrita, nunca retroceder na sessão e observar causas antes de seus efeitos.
3. Escolha leituras linearizáveis para decisões que exigem o último valor confirmado. Para invariantes entre registros, verifique também isolamento e atomicidade. Use consistência causal para dependências e eventual quando a convergência bastar. Um limite rígido de defasagem exige evidência de atualização.

Em **modo somente leitura**, entregue o diagnóstico e os achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Encerre sem alterar sistemas ou injetar falhas.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

## Parte 2 — Implementação e validação

1. Verifique as garantias documentadas do armazenamento durante falhas e mudanças de topologia. Em um conjunto fixo de N réplicas, R leituras e W confirmações com R + W > N garantem interseção dos conjuntos. Isso sozinho não prova linearizabilidade. Confira ordenação de versões e tratamento de escritas concorrentes.
2. Propague a versão confirmada no escopo autorizado. Para leituras monotônicas, mantenha também a versão mais recente já vista. Para dependências entre partições, use o contexto causal do armazenamento. Não compare posições de logs independentes como números globais.
3. Sirva dados do cache ou da réplica apenas se satisfizerem o requisito. Caso contrário, aguarde até o prazo, consulte uma fonte com garantia suficiente ou retorne indisponibilidade explícita. Impeça que respostas atrasadas sobrescrevam versões mais novas.
4. Em ambiente isolado, atrase a replicação, alterne regiões, reordene respostas e simule perda de quórum. Registre início, fim, sessão e versões por operação. Verifique que a sessão não retrocede, que efeitos não precedem dependências e que os dados convergem após a recuperação.
5. Compare latência p99, defasagem, violações e carga na fonte antes e depois. Libere por fluxo e reverta o roteamento para um caminho que preserve a garantia se houver violação.

Entregue a matriz de garantias, o diagrama dos caminhos de leitura, as mudanças, os históricos de teste e as limitações observadas.

### Exemplo

Para garantir leituras monotônicas e visibilidade após escrita, atualize o perfil para a versão 12. Com uma réplica na versão 10, confirme que a sessão recebe pelo menos a versão 12 ou uma falha explícita.

## Skills relacionadas

- [database-replication-and-failover](../database-replication-and-failover/SKILL.md) para configuração das réplicas.
- [read-models-and-projections](../read-models-and-projections/SKILL.md) para projeções de eventos.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
