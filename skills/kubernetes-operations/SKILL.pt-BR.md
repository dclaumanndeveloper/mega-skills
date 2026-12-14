---
name: kubernetes-operations
description: "Use when reviewing or operating Kubernetes workloads: manifests or Helm charts, resource requests and limits, probes, rollouts and rollbacks, disruption budgets, config and secrets delivery, and cluster troubleshooting. Use para revisar e operar cargas no Kubernetes: manifestos e Helm, requests e limits, probes, rollouts e rollbacks, PodDisruptionBudget, configuração e diagnóstico de falhas."
---

# Operação de cargas no Kubernetes

Esta skill trata da **operação e da confiabilidade das cargas no cluster**. Privilégios, montagens e rede dos contêineres ficam em `../container-runtime-hardening/SKILL.md`, escalonamento em `../autoscaling-and-capacity-management/SKILL.md`, provisionamento do cluster e da nuvem em `../infrastructure-as-code/SKILL.md`, métricas e traces em `../microservices-observability/SKILL.md` e metas de confiabilidade em `../slo-and-error-budget/SKILL.md`.

## Parte 1 — Leitura e diagnóstico

1. Levante o inventário: cluster, versão, namespaces, forma de entrega (manifestos, Helm, Kustomize ou GitOps) e cada carga com tipo (Deployment, StatefulSet, Job, CronJob), réplicas e dependências. Confirme o contexto e o namespace antes de qualquer comando para não atuar no cluster errado.
2. Revise os manifestos: imagens fixadas por versão ou digest, `requests` e `limits` coerentes com o consumo medido, `readinessProbe`, `livenessProbe` e `startupProbe` com critérios que não derrubam pods saudáveis, estratégia de rollout (`maxSurge`, `maxUnavailable`), `PodDisruptionBudget`, distribuição entre nós e zonas (anti-afinidade ou `topologySpreadConstraints`) e encerramento gracioso (`preStop`, `terminationGracePeriodSeconds`).
3. Revise a entrega de configuração e segredos: ConfigMaps e Secrets separados do código, rotação sem recriar tudo e nenhum valor sensível em manifesto versionado, conforme `../secrets-and-credential-management/SKILL.md`. Verifique o armazenamento (PVC, classe de storage, backup) das cargas com estado.
4. Para uma falha em curso, siga o caminho dos sintomas: estado do pod (`Pending`, `CrashLoopBackOff`, `ImagePullBackOff`, `OOMKilled`, `Evicted`), eventos, logs atuais e anteriores, probes, quotas, taints e capacidade dos nós. Separe causa na aplicação, na configuração e no cluster.

Em **modo somente leitura**, use apenas comandos de leitura (`get`, `describe`, `logs`, `events`, `diff`), sem aplicar, apagar, reiniciar ou editar recursos, e entregue os achados no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Valide antes de aplicar: lint e renderização dos manifestos ou do chart, validação de esquema, `diff` contra o estado atual e dry-run no servidor. Aplique primeiro em um ambiente não produtivo.
2. Faça a menor mudança que ataca a causa confirmada, e uma por vez: ajuste de recursos a partir de medições, probes corrigidas, `PodDisruptionBudget`, distribuição entre zonas ou estratégia de rollout. Mantenha tudo versionado e, em GitOps, altere o repositório em vez do cluster.
3. Acompanhe o rollout (`rollout status`) e defina o critério de sucesso e o de reversão antes de começar. Em falha, reverta para a revisão anterior e preserve eventos e logs para análise.
4. Valide o comportamento: troca de nó ou drenagem sem indisponibilidade, reinício de pods com encerramento gracioso, comportamento sob limite de memória e recuperação após falha de uma réplica ou zona, em ambiente autorizado e conforme `../service-resilience-testing/SKILL.md`.
5. Registre o diagnóstico e a mudança: sintoma, evidência, causa, alteração, resultado medido, como reverter e riscos residuais.

## Entrega

Entregue o inventário, os achados priorizados, as mudanças validadas (diff e dry-run), o resultado do rollout, o plano de reversão e o que ficou sem verificar.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para pods reiniciando em produção: `describe` mostra `OOMKilled` e o `limit` de memória está abaixo do uso medido. Ajuste `requests` e `limits` em homologação, valide o rollout com critério de reversão e confirme que não há novos reinícios nem queda de disponibilidade.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
