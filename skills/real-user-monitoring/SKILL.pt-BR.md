---
name: real-user-monitoring
description: "Use when instrumenting real user monitoring for browser experience, Web Vitals, client errors, and release comparisons. Use para instrumentar monitoramento de usuários reais para experiência no navegador, Web Vitals, erros e comparação de releases."
---

# Monitoramento de usuários reais

## Parte 1 — Leitura e planejamento

Identifique jornadas, tipos de navegação, navegadores, requisitos de consentimento, versões e limitações de coleta. Defina rotas normalizadas, grupos de dispositivos, amostragem, privacidade e evidência mínima para comparações. Em modo somente leitura, entregue o plano de instrumentação.

## Parte 2 — Implementação e validação

1. Reutilize SDK compatível ou biblioteca de Web Vitals. Capture tempos de campo suportados e erros com atributos limitados de rota e versão. Instrumente navegação SPA quando suportada e identifique a semântica de cada medição. Respeite consentimento e remova identificadores em URLs, payloads e campos sensíveis antes de enviar.
2. Valide eventos ponta a ponta com navegador de teste e confira os tempos com a evidência do navegador. Teste sessões sem consentimento, retentativas, atribuição de versão e cobertura. Informe métricas ausentes e grupos com amostra insuficiente. Trate ausência de telemetria como estado desconhecido.
3. Crie painéis e alertas por jornada, dispositivo e versão. Compare p75 e taxa de erros em grupos equivalentes com amostra suficiente. Combine checagens sintéticas para investigar lacunas de tráfego ou coleta. Entregue instrumentação, regras de privacidade, painéis e evidências.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Compare a latência de interação no checkout móvel antes e depois de um release, conferindo amostra, atribuição de versão e uptime sintético separadamente.

- [browser-monitoring](../browser-monitoring/SKILL.md)
- [frontend-performance-optimization](../frontend-performance-optimization/SKILL.md)

Em instalação parcial, use verificações equivalentes e registre as pendências.
