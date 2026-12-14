---
name: database-replication-and-failover
description: "Use when designing or validating primary-replica database replication, read routing, planned switchovers, or failover. Use para configurar replicação de bancos, rotear leituras e ensaiar a troca segura de primário."
---

# Replicação e failover de bancos de dados

## Parte 1 — Leitura e diagnóstico

1. Identifique motor, versão, serviço gerenciado ou autogerido, primário, réplicas e domínios de falha. Verifique quem decide a promoção, como o quórum funciona e quem pode escrever por cada endpoint, inclusive por conexões diretas ou já abertas.
2. Defina RTO e RPO com os responsáveis. Documente onde o motor confirma uma escrita e onde ela pode ser relida. Compare replicação síncrona e assíncrona considerando latência, perda admissível e disponibilidade quando uma réplica cai. Confirme quais garantias valem para a configuração efetiva.
3. Meça atraso de envio, persistência e aplicação do log conforme os indicadores do motor. Separe leituras que toleram atraso das que precisam enxergar uma escrita recém-confirmada. Defina limites de atraso, capacidade para redirecionar leituras e alertas para perda de quórum ou falha de replicação.
4. Defina critérios distintos para troca planejada e promoção após falha. Identifique como comprovar que o antigo primário perdeu a capacidade de escrever e comparar posições do log na mesma linhagem. Se a perda possível for incerta, registre-a como indeterminada.

Em **modo somente leitura**, entregue topologia, métricas observadas, riscos e plano de ensaio. Registre achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Configure replicação, roteamento e alertas em ambiente isolado com recursos do motor ou provedor. Direcione leituras que exigem consistência ao primário ou use uma garantia equivalente comprovada. Retire réplicas atrasadas do roteamento conforme a política da aplicação.
2. Na troca planejada, drene as escritas e aguarde a réplica alcançar o ponto de corte. Após uma falha, escolha uma candidata íntegra e verifique quanto do log reconhecido está preservado. Suspenda a promoção se faltar quórum, se o bloqueio do antigo primário for incerto ou se a perda estimada ultrapassar o limite aceito. Escale perdas acima do limite ou indeterminadas ao responsável pela decisão.
3. Antes de promover uma única réplica, comprove o bloqueio de escrita do antigo primário pelo mecanismo suportado pelo motor ou provedor. Teste conexões antigas e acessos diretos. Após a promoção, atualize o roteamento, recicle conexões e valide o retorno de leituras e escritas pela aplicação.
4. Reconcilie transações de resultado ambíguo usando identificadores duráveis ou registros de negócio antes de repetir operações. Mantenha o antigo primário isolado até verificar divergências e reconstruí-lo ou reintegrá-lo como réplica com procedimento suportado. Trate a volta ao nó original como nova troca planejada.
5. Ensaie partição de rede com o primário antigo ainda ativo, réplica atrasada e timeout após confirmação no servidor. Use escritas identificáveis para medir perdas e duplicações, confirme um único primário gravável e meça o RTO da falha até a retomada verificada pela aplicação.

## Entrega e limites

Entregue diagrama, configurações, política de leitura, alertas, procedimento de promoção e reintegração, medições e critérios de interrupção. Execute promoções e ensaios em produção apenas no escopo autorizado.

Consulte `../backup-and-recovery/SKILL.md` para restauração e `../service-resilience-testing/SKILL.md` para falhas que envolvam vários serviços. Em instalação parcial, use os procedimentos equivalentes do motor e do projeto.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para direcionar leituras a uma réplica, trate o atraso de replicação (leia do primário logo após escrever), ensaie uma troca planejada em ambiente de teste e meça o tempo de recuperação e a perda de dados.
