---
name: service-mesh-architecture
description: "Use when evaluating or rolling out a service mesh such as Istio or Linkerd for east-west traffic, workload mTLS and service authorization. Use para avaliar ou implantar uma malha de serviços com mTLS, políticas de tráfego e autorização entre microsserviços."
---

# Arquitetura de service mesh

## Parte 1 — Leitura e diagnóstico

1. Mapeie chamadas internas por origem, destino, protocolo, porta e identidade da carga. Identifique pontos de terminação TLS, tráfego fora da malha, comunicação entre clusters e quem controla rotas, certificados e tentativas.
2. Compare a arquitetura atual com Istio, Linkerd e alternativas compatíveis com a plataforma. Verifique nas versões disponíveis o suporte a protocolos, políticas por requisição, proxies por aplicação ou compartilhados, atualização e custo operacional. Justifique a adoção ou a manutenção do desenho atual.
3. Meça sob carga representativa a vazão, erros, latência p50/p95/p99, CPU e memória antes da mudança. Combine limites de aceitação e critérios de reversão. Separe custos do plano de controle e do plano de dados.

Em **modo somente leitura**, entregue o diagnóstico e os achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Encerre sem alterar sistemas ou injetar falhas.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

## Parte 2 — Implementação e validação

1. Se a adoção for indicada, versione a configuração e comece com um par de serviços em homologação. Identifique autoridades de confiança, identidades permitidas e rotação de certificados. Confirme o caminho real de cada conexão.
2. Valide mTLS nas duas pontas antes de exigir modo estrito. Aplique negação por padrão com permissões explícitas por identidade e destino. Restrinja método e rota onde houver suporte de camada de aplicação. Preserve a autorização do usuário na aplicação.
3. Direcione uma fração controlada do tráfego para a nova versão. Atribua a uma única camada as retentativas, limite-as a operações seguras para repetição e respeite o prazo total da chamada. Verifique conexões persistentes durante a drenagem.
4. Correlacione métricas dos proxies com traces da aplicação. Verifique propagação de contexto, erros por rota, recusas de política, validade de certificados e convergência da configuração. Evite registrar segredos.
5. Teste identidades permitidas e negadas, tráfego sem TLS, renovação de certificados, perda do plano de controle e reinício do proxy em ambiente isolado. Compare conexões existentes e novas. Repita a carga inicial e registre diferenças de latência, erros e recursos.
6. Expanda por grupos somente dentro dos limites acordados. Se excedidos, restaure rotas e políticas anteriores compatíveis e valide a proteção antes de retirar proxies.

Entregue a decisão de adoção, diagrama dos fluxos, matriz de permissões, configurações versionadas, resultados comparativos e roteiro de reversão.

### Exemplo

Compare Istio e Linkerd em um piloto de malha de serviços com mTLS. Valide a autorização entre microsserviços permitindo apenas que pedidos consulte o estoque e compare a latência p99 durante a rotação de certificados.

## Skills relacionadas

- [service-discovery-architecture](../service-discovery-architecture/SKILL.md) para resolução de destinos.
- [network-observability-and-diagnostics](../network-observability-and-diagnostics/SKILL.md) para diagnóstico de conectividade.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
