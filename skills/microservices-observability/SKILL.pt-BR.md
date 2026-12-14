---
name: microservices-observability
description: Use when implementing or improving continuous microservice monitoring with metrics, structured logs, distributed traces, dashboards, and alerts. Use também para instrumentar observabilidade em microserviços com métricas, logs estruturados, traces, painéis e alertas.
---

# Monitoramento contínuo de microserviços

Implemente observabilidade para os fluxos críticos, da requisição inicial ao resultado final. Reutilize ferramentas e convenções existentes quando atenderem ao projeto.

## 1. Mapear o ambiente e os objetivos

- Detecte a stack, runtimes, infraestrutura, coletores, destinos de métricas, logs e traces, painéis e rotas de alertas. Mapeie APIs, workers, filas, bancos e dependências externas por ambiente. Identifique lacunas e duplicações da instrumentação existente.
- Defina indicadores e objetivos para disponibilidade, taxa de erros e latência dos fluxos críticos. Em fluxos assíncronos, considere sucesso e atraso até a conclusão, além da resposta HTTP. Se faltarem objetivos, registre a linha de base e os limiares provisórios.
- Para um projeto sem stack, use OpenTelemetry para instrumentação e coleta, Prometheus para métricas e Grafana para visualização. Quando precisar armazenar logs e traces, use destinos compatíveis, como Loki e Tempo. Configure o roteamento de alertas com Grafana Alerting ou Alertmanager conforme o desenho adotado.

## 2. Instrumentar os sinais

| Sinal | O que implementar |
| --- | --- |
| Métricas | Taxa de requisições, erros, histogramas de latência e saturação. Para filas, profundidade, idade da mensagem mais antiga, taxa de conclusão, retries e fila de falhas quando houver. |
| Logs | Eventos estruturados com serviço, ambiente, versão, nível e identificadores de correlação. Defina campos permitidos e filtre segredos, dados pessoais, payloads e cabeçalhos sensíveis antes da emissão. |
| Traces | Propague contexto W3C entre chamadas HTTP e RPC e pelos metadados das mensagens conforme o protocolo. Instrumente publicação e consumo, registrando tentativas e usando vínculos entre spans quando houver lotes, reentregas ou múltiplas origens. |
| Coleta | Monitore saúde do coletor, atraso de ingestão e descarte de dados. Limite cardinalidade com nomes de rota normalizados e rótulos de valores limitados. Mantenha identificadores de usuário e requisição fora dos rótulos de métricas. Configure amostragem, retenção, autenticação e acesso por ambiente. |

## 3. Criar painéis e alertas

- Provisione painéis e regras no mecanismo versionável do projeto. Mostre primeiro os indicadores do fluxo e permita detalhar por serviço, versão e ambiente. Vincule métricas a logs e traces quando a stack oferecer suporte.
- Defina janela, gravidade, destino autorizado, responsável e orientação de resposta por alerta. Quando houver SLO, avalie alertas por taxa de consumo do orçamento de erro. Trate falta de dados como um estado próprio e agrupe alertas relacionados para evitar duplicações.
- Diferencie indisponibilidade da API, atraso de processamento e falha de coleta. Em um worker intermitente, avalie idade e taxa de processamento da fila mesmo quando a API estiver saudável.

## 4. Testar e entregar

- Em um ambiente de teste, gere tráfego representativo com eventos de sucesso, falha e retry. Confirme ingestão, correlação de ponta a ponta, filtragem de campos sensíveis e funcionamento dos painéis.
- Simule violação de uma regra e retorno à normalidade. Confirme disparo, entrega e resolução pelo canal de teste autorizado. Valide o comportamento quando o coletor fica indisponível.
- Entregue instrumentação, configuração de coleta, painéis, regras e instruções de operação. Registre cobertura, limiares, verificações executadas e pendências de implantação por ambiente.

## Medição ponta a ponta de fluxos assíncronos

1. Defina o aceite persistido, o resultado final de negócio, o prazo e o grupo de operações elegíveis. Correlacione produtor, worker e estados posteriores por um identificador estável. Use IDs em logs e traces e limite a cardinalidade dos rótulos de métricas.
2. Meça latência do aceite à conclusão e cumprimento de prazo por operação lógica. Conte retentativas e reentregas separadamente. Calcule o cumprimento em grupos com prazo já vencido e conte pendências vencidas como falhas de prazo. Informe separadamente pendências dentro do prazo. Defina cancelamento, falha definitiva e conclusão tardia. Concilie com o estado oficial e diferencie falta de telemetria de ausência de trabalho.
3. Alerte por atrasos sustentados ou pendências vencidas e vincule idade da fila, retentativas e taxa de conclusão. Atrase um worker em homologação enquanto a API aceita solicitações. Confira se pendências vencidas aparecem antes da conclusão, se cada sucesso tardio é registrado uma vez e se a recuperação preserva os atrasos anteriores.

## Marcadores de mudanças em produção

1. Publique eventos de deploy, feature flags, configuração e reversão a partir das fontes oficiais. Registre identificador estável, serviço, ambiente, revisão, horário efetivo em UTC, região ou grupo afetado e link para a mudança. Diferencie solicitação, conclusão e exposição verificada do tráfego. Exclua segredos e dados pessoais.
2. Elimine duplicatas pelo identificador estável e preserve as transições. Mostre marcadores nos painéis por serviço e ambiente. Compare grupos expostos e de controle em janelas equivalentes e confira volume, mudanças simultâneas e lacunas de telemetria antes de atribuir uma regressão. Mantenha IDs únicos de mudanças fora dos rótulos de métricas.
3. Em homologação, habilite uma flag para um grupo pequeno e verifique que o marcador coincide com a exposição observada. Compare erros e latência dos grupos. Reprocesse um evento e reverta a flag, verificando deduplicação e visibilidade da reversão. Registre configuração, evidências e limitações.

## Impacto das dependências nas jornadas

1. Defina início, conclusão e resultado percebido pelo usuário. Mapeie chamadas em série e em paralelo, timeouts, retentativas e fallbacks. Use traces representativos com contexto propagado. Registre spans ausentes e limites de amostragem e verifique diferenças de relógio entre serviços.
2. Identifique esperas no caminho crítico. Conte esperas sequenciais e o ramo que determina a conclusão de cada junção em paralelo, sem somar spans sobrepostos. Separe tempo e erros das tentativas do resultado final. Distinga falhas absorvidas pelo fallback das percebidas pelo usuário e meça também a latência e os resultados degradados do fallback.
3. Compare grupos afetados e saudáveis sob cargas semelhantes. Correlacione achados dos traces com latência da jornada, taxa de erros e uso de fallback. Trate coincidência temporal como hipótese até obter evidência. Em homologação, atrase uma dependência de teste com fallback ativo e inativo em ensaios separados. Confira quais chamadas atrasam a conclusão, como o resultado ao usuário muda e como traces incompletos limitam a análise. Registre evidências, impacto e caminhos não verificados.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Uma API aceita pedidos, publica em uma fila e devolve sucesso, mas o worker está atrasado. Propague o contexto pela mensagem e relacione as tentativas de processamento ao evento original. Mostre no painel a idade da fila, a taxa de conclusão e os erros do worker. Dispare o alerta de atraso mesmo quando a API estiver disponível e valide o fluxo com dados sintéticos.

- [Datadog Agent, APM e monitores](../datadog-agent-apm-and-monitors/SKILL.md)
- [Configuração do OpenTelemetry Collector](../opentelemetry-collector-configuration/SKILL.md)
- [Monitoramento de uptime e endpoints](../uptime-and-endpoint-monitoring/SKILL.md)

Em instalação parcial, use verificações equivalentes e registre pendências.

- [Operação de Prometheus e Grafana](../prometheus-and-grafana-operations/SKILL.md)
- [Governança e custo de telemetria](../telemetry-governance-and-cost-control/SKILL.md)

Consulte [telemetry-schema-and-compatibility](../telemetry-schema-and-compatibility/SKILL.md).

## Detecção de impacto isolado por locatário

- **Avaliar a cobertura.** Identifique jornadas críticas do SaaS em que um SLO global saudável pode ocultar uma falha restrita a um locatário. Mapeie agrupamentos com cardinalidade limitada, como região, plano ou célula de implantação, e registre como investigar locatários com tráfego baixo ou ausente.
- **Instrumentar e configurar alertas.** Agrupe taxas de erro e latência por dimensões com limite de cardinalidade. Mantenha os identificadores brutos de locatários fora dos rótulos das métricas e use logs ou rastreamentos com controle de acesso para o diagnóstico individual. Quando houver pouco tráfego, exija uma quantidade mínima de eventos para alertas baseados em taxas e cubra os fluxos críticos com verificações sintéticas em locatários de teste dedicados.
- **Validar em homologação.** Simule uma falha na finalização da compra para um locatário de teste enquanto os demais continuam saudáveis. Confirme que a verificação sintética ou o alerta do agrupamento detecta o impacto, que a telemetria restrita identifica o locatário afetado e que locatários saudáveis com pouco tráfego não disparam alertas. Restaure a finalização da compra e confirme a recuperação.
