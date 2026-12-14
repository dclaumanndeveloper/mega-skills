---
name: uptime-and-endpoint-monitoring
description: "Use when setting up external uptime probes for HTTP APIs, TCP endpoints, or TLS certificates. Use para configurar checagens externas de uptime para APIs HTTP, endpoints TCP ou certificados TLS."
---

# Monitoramento de uptime e endpoints

## Parte 1 — Leitura e planejamento

Inventarie endpoints autorizados, regiões, resposta esperada, certificados, responsáveis e objetivos de uptime. Escolha locais de sondagem externos confiáveis. Em modo somente leitura, entregue a matriz de checagens e alertas.

## Parte 2 — Implementação e validação

1. Configure frequência e timeouts limitados para HTTP, TCP e TLS. Valide status HTTP e uma condição segura da resposta quando necessário. Verifique o nome do host e a cadeia de confiança e alerte antes do vencimento do certificado. Use credenciais de teste restritas quando necessário e só altere estado com autorização.
2. Classifique falhas de DNS, conexão, TLS ou resposta. Compare regiões independentes para distinguir indisponibilidade confirmada, falha localizada e falha da sonda. Trate checagens ausentes como desconhecidas e defina manutenção e recuperação.
3. Teste falhas e recuperação controladas sem interromper produção. Verifique sinais regionais, cálculo de uptime, alertas de certificado e roteamento. Entregue configuração, procedimento operacional e evidências.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Monitore uma API pública de duas regiões e confirme que falha na sonda e falha da API geram alertas distintos.

- [microservices-observability](../microservices-observability/SKILL.md)

Em instalação parcial, use verificações equivalentes e registre as pendências.

Consulte [network-observability-and-diagnostics](../network-observability-and-diagnostics/SKILL.md).
