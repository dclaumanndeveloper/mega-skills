---
name: service-resilience-testing
description: "Use when planning, implementing, or running controlled service resilience tests in authorized environments and verifying recovery after dependency failures (e.g. what happens when a dependency goes down, broker or database outage, timeouts, retries and circuit breakers). Use também para planejar e executar testes controlados de resiliência e recuperação a falhas (p. ex.: o que acontece se uma dependência cair, queda de fila ou banco, timeouts, retentativas e circuit breaker)."
---

# Resiliência de serviços e testes de falha

Verifique como a aplicação degrada e se recupera quando uma dependência fica lenta ou indisponível. Use testes reproduzíveis, dados de teste e mecanismos de falha controlados.

## 1. Planejar

- Identifique revisão, ambiente, fluxos críticos, dependências e responsáveis. Defina para cada cenário a falha, alcance, duração máxima, carga, comportamento esperado, evidências, critérios de interrupção e procedimento de recuperação.
- Use ambiente isolado por padrão. Confirme autorização explícita para alvo, janela, alcance e efeito antes de testar em ambiente compartilhado ou produção. Preserve credenciais e dados. Garanta que a intervenção possa ser interrompida e revertida mesmo se o executor falhar.
- Meça a linha de base com a mesma carga e configuração. Defina limites de erros, latência, tempo de recuperação e perda aceitável, conforme o fluxo. Inclua invariantes de negócio, como pedidos aceitos persistidos e efeitos sem duplicação.

## 2. Implementar e executar

| Falha controlada | O que verificar |
| --- | --- |
| Dependência lenta ou indisponível | Timeout, fallback, retries limitados, circuit breaker quando adotado e recuperação. |
| Broker ou consumidor indisponível | Confirmações, durabilidade, atraso, retomada e deduplicação. |
| Instância reiniciada durante processamento | Estado persistido, reconexão, retomada e continuidade do fluxo. |

- Para exercícios com pessoas (game day), formule uma hipótese de estado estável ("com um nó a menos, a taxa de erro continua abaixo de 1%"), comece com o menor alcance e aumente aos poucos, tenha um mediador com poder de interromper, avise as equipes afetadas e registre o que a equipe de plantão detectou e em quanto tempo, além do comportamento do sistema. Reutilize o framework e a infraestrutura de teste do projeto. Prefira dependências simuladas, proxies de teste ou controles do ambiente isolado. Versione configuração e parâmetros. Faça um ensaio curto para confirmar o alvo e a reversão antes de ampliar.
- Execute uma falha por vez para atribuir efeitos. Registre horários antes, durante e depois. Observe o fluxo pelos pontos de entrada normais e correlacione métricas, logs e traces com [microservices-observability](../microservices-observability/SKILL.md). Interrompa ao atingir o limite, perder telemetria ou detectar efeito fora do escopo.
- Remova a condição de falha, inclusive em caso de teste interrompido. Confirme a restauração da configuração, a retomada do tráfego, a drenagem da fila e os invariantes de dados. Quando o serviço continuar degradado, use [incident-response](../incident-response/SKILL.md) conforme o escopo autorizado.

## 3. Entregar e revalidar

- Entregue plano, scripts ou testes, comandos de execução e relatório. Inclua ambiente, revisão, carga, duração, impacto, tempo até recuperação, integridade dos dados, evidências, correções priorizadas e etapas pendentes. Diferencie cenários preparados, simulados e executados.
- Após uma correção autorizada, repita o cenário nas mesmas condições e compare os resultados. Use [automated-regression-testing](../automated-regression-testing/SKILL.md) para manter verificações determinísticas em ambientes isolados. Em instalações parciais, se alguma skill irmã referenciada não estiver instalada localmente, aplique a verificação mínima equivalente e registre o que ficou fora de escopo ou pendente em vez de falhar.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Em homologação isolada, interrompa temporariamente o broker de teste. Confira se pedidos aceitos foram persistidos e se a API respeitou o timeout esperado. Restaure o broker, observe a drenagem da fila e confirme que reentregas não duplicaram efeitos.

## Skills relacionadas

- [business-continuity-and-disaster-recovery-planning](../business-continuity-and-disaster-recovery-planning/SKILL.md) para exercícios de recuperação de desastres.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
