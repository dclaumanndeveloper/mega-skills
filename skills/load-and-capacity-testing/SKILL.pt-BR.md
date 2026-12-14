---
name: load-and-capacity-testing
description: Use when creating load tests, measuring service capacity, diagnosing bottlenecks under load, or adding performance regression checks to CI. Use também para criar testes de carga, medir capacidade, diagnosticar gargalos sob pressão e validar desempenho no CI.
---

# Testes de carga e capacidade

Implemente testes reproduzíveis para serviços autorizados. Use um teste curto para detectar regressões no CI e cenários representativos para medir capacidade sob demanda.

**Modo de execução:** em pedidos de revisão ou auditoria, permaneça em modo somente leitura (sem editar arquivos, alterar CI, fazer deploy ou executar mudanças no ambiente) e entregue apenas diagnóstico e plano priorizado. Avance para modo implementação somente quando o pedido autorizar alterações explicitamente.

## 1. Definir ambiente, carga e critérios

- Detecte stack, ferramentas existentes e pontos de entrada. Reutilize k6, Locust, JMeter ou a ferramenta adotada no projeto. Confirme destino, dependências, dados de teste e limites autorizados de vazão, concorrência e duração.
- Use ambiente isolado por padrão. Para um ambiente compartilhado ou de produção, confirme autorização para o alvo, a janela e a carga antes de iniciar. Use operações de teste com efeitos controlados, isole consumidores externos quando possível e preserve segredos e dados.
- Defina o perfil de tráfego, mistura de operações, autenticação, tamanho de dados, aquecimento e cache. Escolha taxa de chegada para representar tráfego oferecido ou concorrência para representar sessões simultâneas. Registre p95, p99, vazão concluída e erros por operação, além de critérios de sucesso e interrupção. Informe o tamanho da amostra ao interpretar percentis.

## 2. Implementar e executar

| Cenário | Finalidade |
| --- | --- |
| Smoke | Validar o script com poucas operações e verificar respostas esperadas. |
| Carga normal e rampa | Medir o comportamento esperado e encontrar a maior carga sustentada que atende aos critérios. |
| Pico | Verificar o impacto de uma subida rápida e o retorno à condição normal. |
| Carga prolongada | Investigar acúmulo de fila, degradação por tempo e consumo de recursos. |

- Valide o sucesso funcional das respostas. Diferencie timeouts, falhas da aplicação, limites esperados e operações descartadas pelo gerador. Identifique saturação do gerador antes de atribuir o limite ao serviço. Interrompa ao atingir limites autorizados ou condições de segurança.
- Correlacione resultados com CPU, memória, pools, banco, filas e dependências pela [observabilidade de microserviços](../microservices-observability/SKILL.md). Quando necessário, use [otimização de bancos de dados](../database-performance-optimization/SKILL.md) para investigar o gargalo.
- Repita cargas relevantes em condições comparáveis. Informe capacidade observada com o perfil e o ambiente testados. Quando o maior nível testado ainda passar, registre um limite inferior observado e os pontos que ficaram sem medição.

## 3. Configurar regressão de desempenho no CI

- Versione um cenário curto com aquecimento, dados controlados e carga limitada. Execute contra um ambiente de teste reproduzível. Compare com limiares do projeto ou uma linha de base compatível com o runner. Valide amostra e variabilidade antes de tornar um percentil obrigatório.
- Faça o check falhar quando uma regressão confirmada ultrapassar os critérios obrigatórios. Registre falhas de infraestrutura e amostras insuficientes separadamente. Preserve o primeiro resultado de tentativas adicionais e verifique os casos de sucesso e falha antes de vincular o check à [revisão de release](../release-readiness-review/SKILL.md).
- Mantenha cenários extensos sob demanda ou em uma rotina autorizada. Restrinja o acesso dos jobs a credenciais e destinos de teste. Guarde relatórios sanitizados.

## 4. Entregar

Inclua scripts, comandos, configuração de CI e relatório com revisão, dados, ambiente, carga oferecida e concluída, latência, erros e capacidade observada, reportando achados no esquema mínimo `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Registre quais testes e checks foram executados e quais dependem de acesso ou infraestrutura. Em instalações parciais, se alguma skill irmã referenciada não estiver instalada localmente, aplique a verificação mínima equivalente e registre o que ficou fora de escopo ou pendente em vez de falhar.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se a API aceitar requisições rapidamente, mas o atraso da fila crescer, meça o tempo até o processamento terminar. Informe a carga em que o serviço inteiro atende aos critérios. No CI, execute um cenário curto e verifique se a regressão no tempo de conclusão produz falha no check.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
