---
name: database-connection-pooling
description: "Use when sizing or auditing database connection pools, diagnosing checkout saturation, or validating driver and ORM session semantics. Use para dimensionar pools de banco, diagnosticar espera por conexões e validar a compatibilidade de sessões com drivers e ORMs."
---

# Pool de conexões e compatibilidade de sessões de banco

## Parte 1 — Leitura e diagnóstico

1. Identifique motor, provedor, driver, ORM e versões. Desenhe o caminho do cliente até o banco, incluindo pools por processo e proxies intermediários. Inventarie aplicações, workers, migrations e conexões diretas. Registre quais limites valem por nó, instância do proxy e combinação de usuário e banco.
2. Calcule a demanda máxima por destino com o limite por pool, a quantidade de processos e o máximo de réplicas previsto. Inclua versões simultâneas durante o deploy, outros clientes e capacidade reservada para operação. Com proxy, contabilize separadamente conexões de clientes e conexões físicas ao banco. Inclua a redistribuição prevista em falhas.
3. Meça conexões abertas, ocupadas e ociosas, espera por conexão, timeouts, transações longas e reconexões. Compare esses dados com a latência das consultas para localizar a contenção.
4. Identifique dependências de estado de sessão, como tabelas temporárias, alterações de parâmetros, locks de sessão, assinaturas de notificações e prepared statements. Confirme o suporte do motor, do driver, do ORM e do proxy para cada modo de reutilização.

Em **modo somente leitura**, entregue inventário, orçamento por destino, matriz de compatibilidade e plano de testes. Registre achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Dimensione cada camada dentro do orçamento calculado. Limite a fila e a espera por conexão conforme o prazo da operação. Coordene timeouts de conexão, aquisição e consulta, e aplique reconexões limitadas com espera progressiva e aleatoriedade. Preserve capacidade para intervenção operacional.
2. Escolha o modo suportado para cada cliente. No modo por transação, mantenha configurações locais dentro da mesma transação, quando houver suporte. Use modo por sessão ou conexão dedicada para dependências incompatíveis. Valide separadamente prepared statements do protocolo do driver e comandos SQL de preparação.
3. Garanta devolução da conexão em erros e cancelamentos. Faça rollback antes do reuso e descarte conexões cujo estado não possa ser restaurado com segurança. Drene os pools no desligamento. Trate perda de conexão durante confirmação como resultado incerto e repita escritas apenas com garantias de idempotência ou reconciliação.
4. Force a troca de conexão física entre transações e o reaproveitamento do mesmo backend por clientes distintos. Verifique tabelas temporárias, configurações, transações abortadas e ausência de estado residual entre clientes. Teste transações e prepared statements com as versões e configurações reais.
5. Ensaie pico de carga, deploy com réplicas antigas e novas, drenagem e reconexão após falha. Comprove que os limites físicos são respeitados, a fila permanece limitada e a aplicação recupera sem tempestade de novas conexões. Compare a espera por conexão, a taxa de timeouts e a latência com os critérios definidos.

## Entrega e limites

Entregue configuração versionada, orçamento, matriz de compatibilidade, métricas antes e depois e procedimento de reversão. Registre testes executados e cenários pendentes.

Consulte `../database-performance-optimization/SKILL.md` para gargalos de consultas e `../workload-failure-isolation/SKILL.md` para isolamento entre cargas. Em instalação parcial, use as métricas disponíveis e a documentação do motor, driver e proxy.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se a aplicação espera conexões em picos, calcule o limite por instância a partir do máximo do banco e do número de réplicas, meça a espera por conexão e valide o comportamento do driver ao devolver conexões ao pool.
