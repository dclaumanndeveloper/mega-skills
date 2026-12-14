---
name: multi-region-architecture
description: "Use when designing, reviewing, or testing multi-region application architecture, including traffic steering, state placement, consistency trade-offs, data residency, and regional failover (e.g. run in two cloud regions, regional failover, data residency, latency for distant users). Use para projetar, revisar e testar arquitetura multirregião: roteamento de tráfego, posicionamento de estado, consistência, residência de dados e failover regional (p. ex.: rodar em duas regiões da nuvem, failover regional, residência de dados, latência para usuários distantes)."
---

# Arquitetura multirregião

Esta skill trata do **desenho da aplicação** entre regiões. A replicação de um banco fica em `../database-replication-and-failover/SKILL.md`, backups e restauração em `../backup-and-recovery/SKILL.md` e a alocação de clientes em `../saas-tenant-placement-architecture/SKILL.md`.

## Parte 1 — Leitura e diagnóstico

1. Defina com os responsáveis o motivo da multirregião: disponibilidade diante da perda de uma região, latência para usuários distantes ou residência de dados. Registre as metas de RTO e RPO por fluxo e quanto custo e complexidade são aceitáveis. Registre fluxos que podem ficar indisponíveis ou degradados em uma região.
2. Mapeie os componentes por região: entrada de tráfego, DNS e balanceamento, camada de aplicação, filas, caches, armazenamento de objetos, bancos, identidade, segredos e dependências externas que existem em uma única região. Identifique o que é estado compartilhado, o que é local e o que não tem plano de recuperação.
3. Escolha o modelo por fluxo: ativo-passivo, ativo-ativo, ou por célula ou tenant. Registre os requisitos de consistência (escrita em uma região e leitura local, multi-líder com resolução de conflitos), as restrições legais de residência e o efeito do atraso entre regiões sobre as invariantes de negócio.

Em **modo somente leitura**, entregue a matriz `componente | modelo por região | consistência | ponto único de falha | lacuna` e registre os achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Defina onde cada dado é escrito e como é replicado, com resolução explícita de conflitos quando houver escrita em mais de uma região. Garanta que invariantes críticas, como saldo e unicidade, tenham uma região autoritativa ou um mecanismo de coordenação. Respeite a residência com roteamento e armazenamento por jurisdição.
2. Configure a entrada de tráfego com verificação de saúde profunda, políticas de roteamento por latência ou falha e TTL compatível com o RTO. Evite que uma verificação rasa esconda dependências quebradas e que o failover desvie todo o tráfego para uma região sem capacidade. Mantenha capacidade reservada para absorver a região perdida.
3. Elimine dependências cruzadas escondidas: chamadas síncronas entre regiões, segredos, identidade e configuração em uma região só e filas sem espelho. Prefira que cada região opere de forma autônoma e degrade os fluxos não essenciais.
4. Planeje o failover e o retorno: critérios de decisão, quem autoriza, passos automáticos e manuais, reconciliação dos dados escritos durante a divisão e o retorno gradual. Use `../cross-system-data-reconciliation/SKILL.md` para conferir divergências e `../workload-failure-isolation/SKILL.md` para limitar o impacto.
5. Valide em ambiente isolado ou em janela autorizada: perda de uma região, partição entre regiões, atraso de replicação elevado, retorno após o failover e escrita simultânea em duas regiões. Meça o RTO e o RPO obtidos contra as metas, confirme que as invariantes foram preservadas e registre o que não pôde ser testado.

## Entrega

Entregue o desenho por componente, o modelo de consistência, o plano de failover e retorno, a estimativa de custo e as evidências dos testes. Marque componentes, regiões e cenários ainda não verificados. Exercícios de failover em produção exigem autorização explícita.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Em uma API com banco primário em uma região, defina a região autoritativa para escritas, replique leituras para a região secundária, valide a saúde do banco no balanceador e teste a promoção da secundária, medindo o RPO.

## Skills relacionadas

- [business-continuity-and-disaster-recovery-planning](../business-continuity-and-disaster-recovery-planning/SKILL.md) para o plano de recuperação de desastres.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
