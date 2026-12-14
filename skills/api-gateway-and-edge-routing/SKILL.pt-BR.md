---
name: api-gateway-and-edge-routing
description: "Use when designing, reviewing, or changing an API gateway, reverse proxy, or ingress: routing, TLS termination, authentication at the edge, timeouts, retries, header handling, and rollout of route changes. Use para projetar, revisar ou alterar API gateway, proxy reverso ou ingress: roteamento, terminação de TLS, autenticação na borda, timeouts, retentativas, cabeçalhos e implantação de mudanças de rota."
---

# API gateway e roteamento de borda

Esta skill trata da **camada de entrada entre clientes e serviços** (gateway, proxy reverso, ingress). Limites de taxa e backpressure ficam em `../rate-limiting-and-backpressure/SKILL.md`, cabeçalhos de segurança do navegador em `../browser-security-headers/SKILL.md`, cache e CDN em `../cache-strategy-and-invalidation/SKILL.md`, autenticação da aplicação em `../authentication-and-session-management/SKILL.md` e autorização em `../authorization-and-tenant-isolation/SKILL.md`.

## Parte 1 — Leitura e diagnóstico

1. Levante a topologia: o que fica na frente de quê (CDN, balanceador, gateway, ingress, serviços), onde o TLS termina, quem define cada cabeçalho e como as configurações são versionadas e implantadas.
2. Mapeie as rotas: host, caminho, método, destino, versão da API, prioridade entre regras, redirecionamentos e rotas de saúde ou administrativas. Procure regras sobrepostas, rotas esquecidas e serviços internos expostos por engano.
3. Revise o que o gateway decide: autenticação e validação de token na borda, repasse de identidade aos serviços de forma que o cliente não possa forjá-la (cabeçalhos como `X-Forwarded-*` e de usuário), limites de tamanho de corpo e de cabeçalhos, CORS e proteção contra requisições malformadas (WAF, quando houver).
4. Revise a resiliência: timeouts por rota (cliente, gateway e serviço coerentes), retentativas apenas para operações idempotentes, disjuntores, limites de conexão, health checks, comportamento no encerramento de instâncias e streaming ou WebSocket.
5. Revise a observabilidade: identificador de correlação propagado, logs de acesso sem dados sensíveis, métricas por rota (latência, erros, saturação) e alertas, conforme `../microservices-observability/SKILL.md`.

Em **modo somente leitura**, entregue o mapa de rotas, os achados no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada` e o plano de mudança, sem alterar a configuração.

## Parte 2 — Implementação e validação

1. Valide a configuração antes de aplicar (lint, teste de sintaxe, `diff` e ambiente de homologação) e mantenha as rotas como código versionado.
2. Faça mudanças pequenas e reversíveis: nova rota, ajuste de timeout, remoção de exposição indevida ou migração de TLS, uma por vez, com critério de sucesso e de reversão definidos antes.
3. Implante rotas novas de forma gradual (percentual de tráfego, canário ou por cabeçalho) e acompanhe taxa de erro e latência antes de ampliar. Para migrações de versão, mantenha a rota antiga até o tráfego cair, conforme `../api-contract-compatibility/SKILL.md`.
4. Teste: roteamento por host e caminho, precedência de regras, cabeçalhos forjados pelo cliente, corpo acima do limite, timeouts em cascata, serviço indisponível e renovação de certificado.
5. Documente a topologia, as rotas e o procedimento de reversão, e remova regras e certificados obsoletos.

## Entrega

Entregue o mapa de rotas, os achados, as mudanças validadas, a evidência dos testes e da implantação gradual, o plano de reversão e o que ficou sem verificar.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se um serviço confia em um cabeçalho de usuário que o cliente também consegue enviar, faça o gateway remover o cabeçalho de entrada e reescrevê-lo a partir do token validado, e teste com uma requisição forjada que o serviço ignora o valor do cliente.

## Skills relacionadas

- [api-composition-and-bff](../api-composition-and-bff/SKILL.md) para compor respostas e criar BFFs.
- [realtime-updates-and-streaming](../realtime-updates-and-streaming/SKILL.md) para entregar atualizações em tempo real.
- [ddos-waf-and-bot-protection](../ddos-waf-and-bot-protection/SKILL.md) para WAF, DDoS e proteção contra bots na borda.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
