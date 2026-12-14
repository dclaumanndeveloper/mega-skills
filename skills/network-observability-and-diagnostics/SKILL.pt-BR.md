---
name: network-observability-and-diagnostics
description: "Use when diagnosing service-to-service connectivity from workload networks using DNS, TCP, TLS, and application probes. Use para diagnosticar conectividade entre serviços a partir das redes das cargas com sondas DNS, TCP, TLS e de aplicação."
---

# Observabilidade e diagnóstico de rede

## Parte 1 — Leitura e planejamento

1. Mapeie cargas de origem autorizadas, nomes e portas dos destinos, resolvedores DNS e intermediários como proxies e gateways de service mesh. Registre regiões, clusters e políticas de rede esperadas. Identifique sondas externas para comparação.
2. Defina o resultado esperado de resolução DNS, conexão TCP, identidade TLS e resposta de aplicação. Registre lacunas de cobertura e diferencie falhas confirmadas de etapas posteriores não executadas. Em modo somente leitura, entregue o mapa e o plano de diagnóstico.

## Parte 2 — Implementação e validação

1. Use sondas autorizadas em redes representativas, com DNS, saída de rede e confiança equivalentes às cargas quando viável. Restrinja alvos, frequência, concorrência e timeouts. Use verificações somente leitura de aplicação e preserve credenciais e payloads fora da telemetria. Use [uptime-and-endpoint-monitoring](../uptime-and-endpoint-monitoring/SKILL.md) para disponibilidade externa.
2. Registre sucesso, tipo de falha e latência separadamente para DNS, conexão, negociação TLS e resposta da aplicação. Limite cardinalidade por origem e destino, diferencie conexão reutilizada de nova negociação e trate sonda ausente como saúde desconhecida. Correlacione resultados com erros e latência do cliente real.
3. Configure alertas acionáveis e compare origens afetadas e saudáveis. Em homologação, simule falha controlada de DNS para uma dependência de teste enquanto o endpoint externo continua acessível. Valide classificação, roteamento e recuperação. Entregue configuração, evidências e passos de diagnóstico.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Workers de um cluster não resolvem uma dependência enquanto a API pública responde. Confirme que a sonda interna acusa falha de DNS no cluster afetado e marca TCP e TLS como etapas não avaliadas.

Em instalação parcial, use verificações internas e externas equivalentes e registre lacunas.
