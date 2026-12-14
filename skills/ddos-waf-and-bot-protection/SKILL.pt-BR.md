---
name: ddos-waf-and-bot-protection
description: "Use when protecting internet-facing applications from volumetric attacks, malicious bots, and web exploits: WAF rules, layered DDoS mitigation, bot challenges, credential stuffing defense, tuning, and attack response. Use para proteger aplicações expostas à internet contra ataques volumétricos, bots maliciosos e explorações web: regras de WAF, mitigação de DDoS em camadas, desafios a bots, defesa contra credential stuffing, ajuste e resposta a ataques."
---

# Proteção contra DDoS, WAF e bots

Esta skill trata da **defesa na borda contra tráfego hostil**. Os limites de uso dentro da aplicação ficam em [rate-limiting-and-backpressure](../rate-limiting-and-backpressure/SKILL.md), o roteamento da entrada em [api-gateway-and-edge-routing](../api-gateway-and-edge-routing/SKILL.md), regras de negócio contra abuso em [business-flow-abuse-prevention](../business-flow-abuse-prevention/SKILL.md), a segmentação de rede em [cloud-network-segmentation](../cloud-network-segmentation/SKILL.md), a autenticação em [authentication-and-session-management](../authentication-and-session-management/SKILL.md) e a resposta a eventos em [incident-response](../incident-response/SKILL.md). Teste e mude regras só em sistemas autorizados.

## Parte 1 — Leitura e planejamento

1. Mapeie a superfície exposta: domínios, endereços, APIs, formulários de login e de cadastro, buscas e outros pontos caros ou sensíveis, quem fica na frente (CDN, balanceador, gateway) e se a origem pode ser acessada sem passar pela borda.
2. Levante o tráfego legítimo de referência: volume por rota e por hora, países e redes comuns, clientes de API e parceiros que automatizam acessos de forma legítima, e picos previsíveis (campanhas, eventos). Sem essa linha de base, não se distingue ataque de sucesso.
3. Liste as ameaças relevantes: inundação volumétrica e de protocolo, esgotamento de aplicação (rotas caras), credential stuffing e força bruta, raspagem de conteúdo ou preço, criação de contas falsas, ataques às vulnerabilidades web conhecidas e abuso de APIs.
4. Revise a proteção existente: regras e modo (monitorar ou bloquear), lista de exceções, tempo de resposta a ataques, contrato com o provedor, custo em caso de pico e quem pode mudar regras de madrugada.

Em **modo somente leitura**, entregue os achados sobre a proteção de borda existente no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar o projeto.

## Parte 2 — Implementação e validação

1. Proteja a origem: aceite tráfego apenas da borda (lista de redes do provedor, túneis ou autenticação entre borda e origem), esconda o endereço real, e use capacidade elástica ou serviço de mitigação de DDoS para ataques volumétricos que a aplicação não absorve.
2. Configure o WAF em camadas: regras gerenciadas contra explorações comuns, regras próprias para rotas sensíveis, limites de taxa por cliente e por rota cara, e validação de tamanho, método e tipo de conteúdo. Comece em modo de monitoramento, revise os falsos positivos e só então bloqueie.
3. Trate bots por comportamento e reputação, e não só por bloqueio de endereço: desafios progressivos (invisíveis, depois interativos) para o tráfego suspeito, sinais como taxa, impressão do cliente e sequência de ações, e permissões explícitas para bots legítimos e parceiros. Considere o efeito sobre acessibilidade e privacidade.
4. Defenda a autenticação contra credential stuffing: limites por conta e por origem, detecção de senhas vazadas, autenticação multifator, resposta uniforme que não revele quais contas existem, e alerta de tentativas em massa, conforme [authentication-and-session-management](../authentication-and-session-management/SKILL.md).
5. Prepare a resposta a ataques: runbook com sinais, quem decide mudar regras, como ativar um modo de maior proteção (desafio global, bloqueio por país, página de espera), canal com o provedor e comunicação com clientes. Faça simulações autorizadas e meça o efeito sobre usuários legítimos.
6. Monitore e ajuste continuamente: volume bloqueado e permitido por regra, falsos positivos, custo, tempo de detecção e de mitigação. Revise as regras a cada incidente e a cada mudança relevante da aplicação.

## Entrega

Entregue o mapa da superfície e do tráfego de referência, as regras de WAF e de bots com o modo de cada uma, a proteção da origem, as defesas da autenticação, o runbook de ataque com simulações, as métricas e os falsos positivos tratados.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para uma loja que sofre credential stuffing no login, coloque o WAF em modo de monitoramento por uma semana, ative limites por conta e por origem e desafio progressivo, bloqueie a origem aberta para a internet e simule um pico para validar o runbook sem afetar compradores.

## Skills relacionadas

- [rate-limiting-and-backpressure](../rate-limiting-and-backpressure/SKILL.md) para limites de uso dentro da aplicação.
- [api-gateway-and-edge-routing](../api-gateway-and-edge-routing/SKILL.md) para a entrada de tráfego e o roteamento.
- [business-flow-abuse-prevention](../business-flow-abuse-prevention/SKILL.md) para abuso das regras de negócio.
- [incident-response](../incident-response/SKILL.md) para conduzir o ataque em andamento.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
