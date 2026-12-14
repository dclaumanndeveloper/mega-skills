---
name: business-flow-abuse-prevention
description: "Use when defending business flows such as coupons, referrals, reservations, or credits with server-side invariants. Use para proteger regras de negócio em cupons, indicações, reservas e créditos."
---

# Prevenção de abuso em fluxos de negócio

## Parte 1 — Leitura e diagnóstico

1. Inventarie fluxos de valor e seus pontos de entrada, incluindo API, workers e operações administrativas. Identifique quem pode iniciar, aprovar e cancelar cada transição e qual registro é a fonte de verdade.
2. Expresse as regras como invariantes verificáveis. Para cada regra, registre estados permitidos, entidade, organização, unidade, vigência e tratamento de cancelamento ou expiração. Exemplos incluem um resgate por conta elegível ou a soma de reservas ativas dentro da capacidade disponível.
3. Identifique onde a regra é verificada e onde o efeito é confirmado. Mapeie concorrência, rotinas legadas, versões simultâneas e efeitos em sistemas externos. Defina sinais para violações existentes e critérios para medir impacto em operações legítimas.

Em **modo somente leitura**, entregue a matriz `fluxo | regra | fonte de verdade | ponto de controle | evidência`. Registre achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Aplique as regras no servidor em todos os caminhos que produzem o efeito. Use identidade e elegibilidade verificadas no servidor. Calcule valores e limites a partir de registros autorizados conforme a regra vigente.
2. Garanta que a validação e a confirmação do efeito respeitem a mesma unidade atômica. Use restrições de unicidade, atualizações condicionais ou transações adequadas ao motor. Em operações distribuídas, reserve capacidade e defina confirmação, expiração e compensação observáveis.
3. Reaproveite idempotência e reconciliação para novas tentativas e resultados incertos. Registre a operação e os efeitos pendentes conforme as garantias do projeto. Documente exceções administrativas com identidade, motivo, escopo e prazo.
4. Valide com dados sintéticos e integrações isoladas. Cubra transições permitidas, elegibilidade ausente, limites exatos, dados legados, cancelamento, expiração e concorrência. Confira a regra nos registros persistidos após cada confirmação relevante e após recuperação de falha parcial. Verifique que decisões recusadas não geram benefícios nem efeitos externos.
5. Monitore violações confirmadas, recusas e abandono dos fluxos legítimos. Concilie os resultados com a fonte de verdade. Defina o procedimento para casos preexistentes e aplique ajustes de dados apenas no escopo autorizado.

## Entrega

Entregue as regras versionadas, os pontos de controle, as evidências dos testes, as métricas e o plano de implantação e reversão. Marque integrações e estados ainda não verificados.

Consulte `../idempotency-and-reconciliation/SKILL.md` para repetição segura e `../rate-limiting-and-backpressure/SKILL.md` para limites de tráfego. ## Skills relacionadas

- [ddos-waf-and-bot-protection](../ddos-waf-and-bot-protection/SKILL.md) para o abuso de tráfego e bots antes das regras de negócio.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para um cupom de primeira compra, garanta no servidor que cada conta resgata uma vez, mesmo com duas requisições simultâneas, que o cancelamento do pedido não libera o cupom para reuso indevido e que a regra vale também para o painel administrativo e para o worker de reembolso.

Em instalação parcial, use as garantias equivalentes do armazenamento e das integrações.
