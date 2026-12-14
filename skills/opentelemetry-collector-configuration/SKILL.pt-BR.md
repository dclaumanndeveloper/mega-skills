---
name: opentelemetry-collector-configuration
description: "Use when configuring or troubleshooting OpenTelemetry Collector pipelines, OTLP endpoints, and export reliability. Use para configurar ou diagnosticar pipelines, endpoints OTLP e confiabilidade de exportação do OpenTelemetry Collector."
---

# Configuração do OpenTelemetry Collector

## Parte 1 — Leitura e planejamento

Mapeie sinais, transportes OTLP, topologia, distribuição do Collector e limites do destino. Defina onde aplicar filtragem, lote, amostragem e filas. Em modo somente leitura, entregue o plano de pipelines e falhas.

## Parte 2 — Implementação e validação

1. Fixe a versão suportada do Collector e verifique a disponibilidade dos componentes. Configure receivers, processors e exporters por sinal e referencie-os nos pipelines. Restrinja interfaces de recepção e exija autenticação e TLS entre fronteiras de confiança. Carregue credenciais de fontes aprovadas.
2. Configure limites de memória, lotes, filas limitadas e retentativas conforme vazão e perda toleradas. Use armazenamento persistente quando a fila precisar sobreviver a reinícios e houver suporte. Remova atributos sensíveis antes de exportar. Em amostragem posterior, encaminhe spans do mesmo trace de forma consistente.
3. Valide a configuração com métricas, logs e traces sintéticos. Confira sinais aceitos, exportados e descartados, ocupação de filas e recuperação após indisponibilidade do exportador. Entregue configuração, limites, evidências e plano de implantação ou reversão.

## Monitoramento ponta a ponta da coleta

1. Emita sinais sintéticos identificáveis e sem dados sensíveis para os pipelines críticos. Use identificação com cardinalidade limitada, janela de chegada e rota representativa de ingestão e exportação.
2. Verifique a chegada no destino com uma sonda independente do Collector monitorado. Alerte por sinais ausentes ou atrasados e monitore a própria execução da sonda por um canal independente. Diferencie ambiente sem tráfego, falha na emissão, atraso no pipeline e falha na verificação do destino.
3. Em homologação, simule perda de conectividade, bloqueio de exportação e interrupção da sonda. Confira atraso, alerta, recuperação e sinais descartados. Entregue configuração, evidências e ação esperada por cenário.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Interrompa temporariamente um exportador de teste e verifique que o Collector enfileira sinais dentro dos limites e esvazia a fila após a recuperação.

- [microservices-observability](../microservices-observability/SKILL.md)

Em instalação parcial, use verificações equivalentes e registre as pendências.
