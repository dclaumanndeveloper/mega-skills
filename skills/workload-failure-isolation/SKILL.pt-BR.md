---
name: workload-failure-isolation
description: "Use when workloads contend for shared resources and a critical flow needs isolation from saturation or dependency failures, or when designing graceful degradation and read-only fallback. Use ao projetar bulkheads entre cargas de trabalho, degradação controlada e recuperação gradual após falhas parciais."
---

# Isolamento de falhas entre cargas de trabalho

## Parte 1 — Leitura e diagnóstico

1. Identifique as jornadas críticas e as cargas que competem com elas. Trace filas, executores, pools de conexão e recursos compartilhados nas dependências. Inclua limites por réplica e globais, como CPU, I/O, conexões, locks e cotas do provedor.
2. Meça a referência por jornada em condições normais e de pico. Defina a vazão mínima, a latência e o limite de erros da jornada protegida. Identifique onde a espera ou a falha se propaga e qual recurso precisa de reserva, teto ou isolamento físico.
3. Defina como cada classe será identificada e o que ocorrerá quando sua capacidade acabar. Considere atraso, rejeição ou degradação compatível com o contrato. Defina um teto global que caiba na capacidade medida da dependência e critérios para reavaliar a reserva.
4. Monte uma matriz por jornada com funções essenciais e opcionais, dependências, operações permitidas em cada modo e aviso ao usuário. Para cada falha, escolha entre resposta parcial, leitura com defasagem limitada, adiamento e bloqueio. Registre condições de entrada, saída e intervenção manual.

Em **modo somente leitura**, entregue o mapa de contenção, a matriz, o plano de validação e os achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Encerre sem alterar configurações ou provocar falhas.

## Parte 2 — Implementação e validação

1. Separe filas, executores ou pools no ponto de contenção identificado. Reserve capacidade para a jornada crítica e limite o consumo das demais. Valide o orçamento agregado após escalonamento e deploys com versões simultâneas. Se a mesma dependência continuar compartilhando CPU, I/O ou locks, imponha limites também nessa camada ou use um recurso isolado conforme a necessidade.
2. Use classificação confiável no ponto de entrada. Preserve a classe em tarefas assíncronas e aplique o limite antes de adquirir o recurso escasso. Limite espera e repetição e libere recursos no cancelamento. Quando houver empréstimo de capacidade ociosa, comprove que a reserva pode ser recuperada a tempo. Reutilize [rate-limiting-and-backpressure](../rate-limiting-and-backpressure/SKILL.md) para as políticas de admissão e fluxo.
3. Em ambiente de teste, reproduza carga simultânea nas jornadas. Compare checkout e exportações com o mesmo banco, por exemplo. Sature as exportações e verifique se o checkout preserva suas metas mesmo quando consultas de exportação ocupam CPU, I/O ou locks. Inclua dependência lenta, fila cheia, aumento de réplicas e recuperação do trabalho acumulado. Use [service-resilience-testing](../service-resilience-testing/SKILL.md) para ensaios controlados de falha.
4. Registre por classe latência de cauda, sucesso, rejeição, espera e uso dos recursos. Verifique o teto global e o tempo de recuperação da fila. Antes de ampliar a mudança, defina como reverter o roteamento e drenar filas sem perder ou processar duas vezes o trabalho em andamento.

### Degradação controlada e recuperação gradual

1. Use erros, latência e saturação por dependência para automatizar mudanças de modo apenas nas jornadas afetadas. Defina limites e janelas distintos para entrada e saída com base nas metas medidas. Exija estabilidade antes de restaurar funções. Bloqueie imediatamente operações sem garantia de integridade ou autorização.
2. Use [feature flags emergenciais](../feature-flag-management/SKILL.md) para desligar funções opcionais com responsável, prazo e registro das mudanças. Defina um padrão seguro se o serviço de flags falhar. Uma intervenção manual nunca deve liberar operações inseguras.
3. No modo somente leitura, bloqueie as mutações afetadas no servidor, inclusive em tarefas assíncronas. Preserve trabalho aceito e reconcilie efeitos incertos antes da retomada. Siga [APIs redundantes](../secure-redundant-apis/SKILL.md) para limites de retentativas. Ao usar cache, valide autorização atual, organização e idade máxima. Informe a defasagem e diferencie dados indisponíveis de resultados vazios.
4. Restaure funções por grupos, limite a drenagem das filas e volte ao modo anterior se os indicadores piorarem. Meça duração por modo, usuários afetados, conclusão das jornadas essenciais e operações bloqueadas. Entregue a matriz e o histórico das transições com os resultados dos testes.
5. Em ambiente isolado, interrompa recomendações e confirme que a compra continua. Se o pagamento ficar incerto, mantenha o pedido pendente sem repetir a cobrança. Simule cache vencido, indisponibilidade das flags e falhas intermitentes. Verifique que não há escritas proibidas, alternância rápida de modos nem duplicação na retomada.

Entregue o mapa de contenção, os recursos isolados, os orçamentos por classe e global, os resultados dos testes e a estratégia de reversão.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Teste bulkheads entre cargas de trabalho e degradação controlada durante a saturação. Separe filas e pools de conexões de relatórios e checkout. Limite a concorrência dos relatórios, adie o excedente e verifique a latência do checkout sob carga. Retome os relatórios gradualmente após a recuperação.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
