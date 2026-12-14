---
name: api-product-and-developer-portal
description: "Use when offering an API as a product: developer portal, onboarding, customer API key security, rotation and revocation, plans and quotas, sandbox, versioning and deprecation policy, support, and usage analytics. Use ao oferecer uma API como produto: portal do desenvolvedor, onboarding, segurança, rotação e revogação de chaves de API, planos e cotas, ambiente de testes, política de versões e descontinuação, suporte e métricas de uso."
---

# API como produto e portal do desenvolvedor

Esta skill trata da **experiência e da operação de uma API pública ou de parceiros**. O desenho técnico das rotas fica em [rest-api-design](../rest-api-design/SKILL.md), a documentação e os SDKs em [api-documentation-and-sdks](../api-documentation-and-sdks/SKILL.md), a compatibilidade entre versões em [api-contract-compatibility](../api-contract-compatibility/SKILL.md), limites de uso em [rate-limiting-and-backpressure](../rate-limiting-and-backpressure/SKILL.md), planos e cotas em [subscription-entitlements-and-quotas](../subscription-entitlements-and-quotas/SKILL.md) e a entrada de tráfego em [api-gateway-and-edge-routing](../api-gateway-and-edge-routing/SKILL.md).

## Parte 1 — Leitura e planejamento

1. Defina quem são os desenvolvedores que vão usar a API (parceiros, clientes, comunidade), o que eles querem construir e como o sucesso será medido (tempo até a primeira chamada bem-sucedida, uso ativo, retenção).
2. Percorra a jornada como um desenvolvedor novo: encontrar a documentação, criar a conta, obter uma chave, fazer a primeira chamada, entender os erros, pedir ajuda e subir para a produção. Registre onde trava e quanto tempo leva.
3. Defina a política de acesso: autenticação (chaves, OAuth), escopos mínimos, ambientes de teste e de produção, aprovação para dados sensíveis e termos de uso, incluindo o que é proibido e as consequências.
4. Defina os planos: gratuito, pago e sob contrato, com limites de taxa e de volume, comportamento ao exceder (erro claro, não bloqueio surpresa), cobrança por uso quando houver e o que cada plano inclui em suporte e nível de serviço.
5. Defina o ciclo de vida: política de versões, prazo mínimo de aviso para descontinuar, canal de comunicação de mudanças e como migrar.

Para revisar chaves emitidas a clientes, inventarie por identificador público o titular, a organização, o ambiente, os escopos, as origens permitidas, a validade e o último uso. Sinalize chaves sem prazo, sem responsável, inativas ou com privilégios excessivos. Rastreie armazenamento, exposição em logs e propagação de revogações até cada gateway e réplica sem coletar segredos.

Em **modo somente leitura**, entregue os achados sobre a experiência da API existente no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar o projeto.

## Parte 2 — Implementação e validação

1. Construa o portal com início rápido que leva à primeira chamada em minutos, referência gerada do contrato, exemplos executáveis em linguagens comuns, um ambiente de testes (sandbox) com dados fictícios e uma página de estado e de mudanças.
2. Automatize o onboarding: cadastro, geração e rotação de chaves com escopo, painel de uso e de erros por chave, e revogação imediata. Nunca mostre a chave completa depois de criada e permita várias chaves por conta.
3. Aplique planos e limites no gateway, retorne cabeçalhos com o consumo e o tempo para renovar a cota, e avise por e-mail ao se aproximar do limite. Registre o uso por conta para cobrança e análise, conforme [subscription-entitlements-and-quotas](../subscription-entitlements-and-quotas/SKILL.md).
4. Ofereça suporte proporcional: base de perguntas, canal de contato, tempo de resposta por plano e um modelo de relato de problemas com o identificador de correlação da requisição.
5. Comunique mudanças com antecedência: aviso de descontinuação com data, cabeçalhos de aviso nas respostas, guia de migração e acompanhamento de quem ainda usa a versão antiga antes de desligá-la.
6. Meça e melhore: tempo até a primeira chamada, taxa de erro por rota, rotas mais usadas, desistência no onboarding e satisfação dos desenvolvedores, e revise a jornada com base nesses dados.

### Proteção de chaves de API de clientes

1. Para chaves opacas usadas apenas para verificação, gere um identificador público e um segredo aleatório de alta entropia com gerador criptográfico. Exiba o segredo uma vez por TLS. Persista apenas o hash do segredo e compare em tempo constante. Use cabeçalho protegido e oculte o valor em logs e traces. Para segredos que precisam ser recuperados, como os de assinatura compartilhada, use [gestão de credenciais](../secrets-and-credential-management/SKILL.md).
2. A cada chamada valide estado, validade, organização, ambiente, escopo da ação e acesso ao recurso. Para restrições de origem, use identidade mTLS ou endereço de rede verificado por proxy confiável. Não confie apenas no cabeçalho Origin.
3. Em rotação planejada, emita a substituta com sobreposição limitada, confirme a migração pelo identificador e revogue a anterior no prazo. Em suspeita de exposição, revogue sem sobreposição. Invalide caches em todas as regiões, limite a validade das entradas pelo prazo de revogação e pela expiração da chave e negue acesso se não puder confirmar o estado dentro desse prazo.
4. Alerte o responsável sobre desvios de volume, origens incomuns e picos de recusas por identificador. Use chaves fictícias para testar renovação sem interrupção, expiração, escopo insuficiente, origem negada, troca de organização e uso de chave de teste em produção simulada. Simule perda do evento de invalidação com cache preenchido. Entregue o tempo máximo observado até a rejeição em todas as réplicas, evidências dos alertas e riscos pendentes.

## Entrega

Entregue o mapa da jornada com os pontos de atrito, o portal e o início rápido, a política de acesso e de planos, o fluxo de chaves, a política de versões e de descontinuação, as métricas acompanhadas e o plano de suporte.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para abrir a API a parceiros, publique um início rápido que leva à primeira chamada em 10 minutos, ofereça sandbox e chaves com escopo, aplique limites por plano com cabeçalhos de consumo e avise a descontinuação de uma versão com 12 meses de antecedência.

## Skills relacionadas

- [rest-api-design](../rest-api-design/SKILL.md) para o desenho técnico das rotas e dos erros.
- [api-documentation-and-sdks](../api-documentation-and-sdks/SKILL.md) para documentação e clientes gerados do contrato.
- [subscription-entitlements-and-quotas](../subscription-entitlements-and-quotas/SKILL.md) para planos, cotas e medição de uso.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
