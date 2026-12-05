---
name: frontend-performance-optimization
description: Use when auditing frontend performance and Core Web Vitals, fixing web performance bottlenecks, or configuring performance budgets in CI.
---

# Desempenho de frontend e Core Web Vitals

Meça jornadas representativas, corrija gargalos comprovados e configure verificações de regressão. Use os recursos de diagnóstico e monitoramento do projeto.

## 1. Auditar

- Confirme revisão, ambiente, rotas, estados autenticados pertinentes, dispositivos e jornadas críticas. Registre condições de rede e CPU, cache frio ou quente e número de repetições. Compare builds equivalentes em modo de produção.
- Para usuários reais, use RUM ou CrUX quando disponível. Registre período, cobertura, granularidade por página ou origem e percentil 75 por dispositivo quando possível. Informe amostra insuficiente ou falta de medição. Preserve a privacidade dos dados coletados.
- Para laboratório, use Lighthouse ou traces do navegador e repita cenários controlados. Use interações roteirizadas para investigar a latência da interação. Trate TBT como sinal diagnóstico de bloqueio da thread principal, mantendo-o distinto de INP medido em campo.

| Métrica | Investigue |
| --- | --- |
| LCP | Resposta do servidor, descoberta e prioridade do recurso principal, tempo de transferência e atraso na renderização. |
| INP | Atraso antes do handler, processamento e apresentação do próximo quadro durante as interações. |
| CLS | Deslocamentos durante carregamento e interações, incluindo mídia sem dimensões, fontes e conteúdo inserido. |

## 2. Corrigir e verificar

- Use traces, cascata de rede e análise do bundle para vincular cada sugestão ao gargalo. Priorize por impacto na jornada. Aplique alterações no ponto de entrada normal e preserve acessibilidade, funcionalidade e comportamento do cache.
- Conforme a evidência, reduza JavaScript e tarefas longas, antecipe a descoberta de recursos críticos, otimize mídia ou reserve espaço para conteúdo dinâmico. Verifique efeitos sobre outras rotas e dispositivos.
- Repita a linha de base sob condições comparáveis. Registre métricas antes e depois, amostra e variabilidade. Após um deploy autorizado, acompanhe as métricas de campo em uma janela suficiente antes de declarar melhora para usuários reais.

## 3. Configurar limites no CI

- Reutilize a infraestrutura de [testes automatizados](../automated-regression-testing/SKILL.md). Versione rotas, condições, ferramentas, repetições e limites. Use orçamentos de tamanho de bundles e recursos e métricas de laboratório estáveis. Escolha os limites pela linha de base e pelos objetivos do projeto.
- Separe falha da aplicação, indisponibilidade do runner e amostra insuficiente no relatório. Verifique um cenário que passa e um que deve falhar antes de tornar o check obrigatório. Vincule à [revisão de release](../release-readiness-review/SKILL.md) quando previsto no projeto.
- Entregue relatório priorizado, alterações, comparação antes e depois e configuração do CI. Informe testes executados e verificações de campo ou de CI ainda pendentes.

### Exemplo

Se a imagem principal for o elemento LCP e aparecer tarde na cascata, confirme quando o navegador a descobre. Ajuste a entrega da imagem e repita as medições. Verifique também CLS, peso transferido e a renderização em tela estreita antes de aplicar o limite no CI.
