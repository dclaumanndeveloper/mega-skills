---
name: frontend-performance-optimization
description: "Use when auditing frontend performance and Core Web Vitals, fixing web performance bottlenecks, or configuring performance budgets in CI (e.g. slow website, Lighthouse and Core Web Vitals, LCP and layout shift, bundle size, performance budget). Use também para auditar Core Web Vitals e desempenho de frontend, corrigir gargalos e configurar orçamentos no CI (p. ex.: site lento, Lighthouse e Core Web Vitals, LCP e deslocamento de layout, tamanho do bundle, orçamento de desempenho)."
---

# Desempenho de frontend e Core Web Vitals

Meça jornadas representativas, corrija gargalos comprovados e configure verificações de regressão. Use os recursos de diagnóstico e monitoramento do projeto.

**Modo de execução:** em pedidos de revisão ou auditoria, permaneça em modo somente leitura (sem editar arquivos, alterar CI, fazer deploy ou executar mudanças no ambiente) e entregue apenas diagnóstico e plano priorizado. Avance para modo implementação somente quando o pedido autorizar alterações explicitamente.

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
- Conforme a evidência, reduza JavaScript e tarefas longas, antecipe a descoberta de recursos críticos, otimize mídia ou reserve espaço para conteúdo dinâmico. Para imagens, sirva formatos modernos com alternativa, tamanhos responsivos (`srcset` e `sizes`) e dimensões declaradas, carregue sob demanda as que ficam fora da primeira dobra, priorize a imagem do LCP e comprima conforme o uso, sem degradar o que o usuário precisa ver. Verifique efeitos sobre outras rotas e dispositivos.
- Repita a linha de base sob condições comparáveis. Registre métricas antes e depois, amostra e variabilidade. Após um deploy autorizado, acompanhe as métricas de campo em uma janela suficiente antes de declarar melhora para usuários reais.

## 3. Configurar limites no CI

- Reutilize a infraestrutura de [testes automatizados](../automated-regression-testing/SKILL.md). Versione rotas, condições, ferramentas, repetições e limites. Use orçamentos de tamanho de bundles e recursos e métricas de laboratório estáveis. Escolha os limites pela linha de base e pelos objetivos do projeto.
- Separe falha da aplicação, indisponibilidade do runner e amostra insuficiente no relatório. Verifique um cenário que passa e um que deve falhar antes de tornar o check obrigatório. Vincule à [revisão de release](../release-readiness-review/SKILL.md) quando previsto no projeto.
- Entregue relatório priorizado, alterações, comparação antes e depois e configuração do CI, reportando achados no esquema mínimo `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Informe testes executados e verificações de campo ou de CI ainda pendentes. Em instalações parciais, se alguma skill irmã referenciada não estiver instalada localmente, aplique a verificação mínima equivalente e registre o que ficou fora de escopo ou pendente em vez de falhar.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se a imagem principal for o elemento LCP e aparecer tarde na cascata, confirme quando o navegador a descobre. Ajuste a entrega da imagem e repita as medições. Verifique também CLS, peso transferido e a renderização em tela estreita antes de aplicar o limite no CI.

## Skills relacionadas

- [react-nextjs-performance](../react-nextjs-performance/SKILL.md) para otimizar aplicações React e Next.js.
- [react-native-expo-performance](../react-native-expo-performance/SKILL.md) para otimizar aplicações React Native e Expo.
- [technical-seo-and-indexing](../technical-seo-and-indexing/SKILL.md) para garantir rastreamento e indexação.
- [webassembly-development-and-integration](../webassembly-development-and-integration/SKILL.md) para cálculo intenso com WebAssembly.
- [cross-browser-and-device-compatibility](../cross-browser-and-device-compatibility/SKILL.md) para o custo de polyfills e a compatibilidade por ambiente.
- [image-production-and-editing](../image-production-and-editing/SKILL.md) para preparar as imagens que a página carrega.
- [sustainable-software-and-carbon-aware-computing](../sustainable-software-and-carbon-aware-computing/SKILL.md) para reduzir o peso e a energia no cliente.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
