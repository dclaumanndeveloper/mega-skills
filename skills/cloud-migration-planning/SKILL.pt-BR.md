---
name: cloud-migration-planning
description: "Use when planning and executing a migration of workloads from on-premises or another provider to the cloud: inventory, strategy, wave planning, cutover, and rollback. Use para planejar e executar a migração de cargas de infraestrutura própria ou de outro provedor para a nuvem: inventário, estratégia, ondas, virada e reversão."
---

# Planejamento de migração para a nuvem

Esta skill trata da **migração de cargas de trabalho** entre ambientes de infraestrutura. Dados entre bancos ficam em `../database-migration/SKILL.md`, provisionamento em `../infrastructure-as-code/SKILL.md`, desenho multirregião em `../multi-region-architecture/SKILL.md`, custos em `../cloud-cost-optimization/SKILL.md` e modernização gradual do código em `../incremental-legacy-modernization/SKILL.md`.

## Parte 1 — Leitura e diagnóstico

1. Defina o objetivo e as restrições: custo, fim de contrato do datacenter, resiliência, prazo, conformidade e residência de dados. Registre o que significa sucesso e quem aprova a virada.
2. Inventarie as cargas e as dependências: aplicações, bancos, filas, jobs, certificados, DNS, integrações, licenças de software, acessos de rede e volumes de dados. Descubra dependências implícitas (IPs fixos, compartilhamentos de arquivos, tarefas agendadas no servidor) com tráfego observado, não só documentação.
3. Classifique cada carga por estratégia (manter, rehost, replatform, refatorar, substituir ou aposentar), com justificativa, risco e esforço. Aposentar o que não é usado reduz a migração.
4. Planeje as ondas: comece por cargas de baixo risco, agrupe o que depende entre si, defina a ordem, a capacidade, a conectividade entre ambientes durante a transição e as janelas.
5. Para cada carga, defina RTO e RPO, critérios de aceite, plano de virada e plano de reversão com ponto sem retorno explícito, e a estimativa de custo comparada ao ambiente atual.

Em **modo somente leitura**, entregue o inventário, a classificação, as ondas e os riscos, no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar ambientes.

## Parte 2 — Implementação e validação

1. Construa o ambiente de destino como código, com rede, identidade, segredos e observabilidade desde o início, e aplique os controles de segurança do destino antes de receber dados reais.
2. Ensaie cada onda em ambiente isolado: cópia dos dados, desempenho, integrações, falhas e reversão. Meça latência e vazão contra a linha de base de origem, conforme `../load-and-capacity-testing/SKILL.md`.
3. Execute a virada na janela aprovada, com redução prévia do TTL de DNS, pausa ou drenagem de escritas quando necessário, verificação por checklist e critérios claros para avançar ou reverter.
4. Mantenha a origem disponível pelo período acordado, acompanhe erros, custo e desempenho e só desligue a origem após a validação, conforme `../system-decommissioning/SKILL.md`.
5. Registre as lições de cada onda e ajuste o plano das próximas.

## Entrega

Entregue o inventário, a classificação por estratégia, o plano de ondas, os resultados dos ensaios, a virada e a reversão de cada carga, a comparação de custo e o que permaneceu sem verificar.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para uma aplicação web com banco e um job agendado em um servidor próprio, classifique como replatform, mapeie as dependências observadas no tráfego, ensaie a onda com uma cópia dos dados, reduza o TTL do DNS e faça a virada com o servidor antigo mantido para reversão.

## Skills relacionadas

- [build-vs-buy-and-vendor-evaluation](../build-vs-buy-and-vendor-evaluation/SKILL.md) para a escolha de serviços e fornecedores da migração.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
