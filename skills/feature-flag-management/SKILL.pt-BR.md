---
name: feature-flag-management
description: "Use when implementing and testing feature flags, managing authorized audience rollouts, or retiring flags and their old code paths (e.g. feature toggles, gradual rollout to a percentage of users, kill switch, clean up obsolete flags). Use também para implementar feature flags, gerenciar liberações por público e remover flags antigas (p. ex.: feature toggles, liberação gradual para parte dos usuários, chave de desligamento, limpar flags obsoletas). Use para ligar ou desligar recursos em produção sem novo deploy."
---

# Feature flags e liberação por público

Implemente controles para ativar funcionalidades por ambiente ou público. Teste ambos os caminhos e confirme as condições para ampliar ou interromper uma liberação.

## 1. Implementar e testar

- Detecte a plataforma e o SDK de flags já usados. Confirme ambiente, chave, responsável, validade, estado inicial e valor seguro se a configuração estiver indisponível. Proteja credenciais e use apenas atributos necessários na avaliação.
- Aplique a flag no ponto de entrada que controla o comportamento real. Para ações do servidor, mantenha a avaliação e a autorização efetiva no servidor. Preserve autenticação, permissões e isolamento entre clientes em ambos os estados.
- Para liberação percentual, use uma chave estável de pessoa ou organização conforme a unidade escolhida. Verifique precedência das regras e estabilidade do grupo entre sessões e réplicas. Mantenha testes separados da configuração de produção.
- Teste flag ligada e desligada, elegibilidade, estado padrão, falha do provedor e atualização ou cache da configuração. Confira fluxos com dados e eventos persistidos em ambas as versões. Registre onde desativar a flag interrompe novos efeitos e quais efeitos já gravados exigem tratamento próprio.

## 2. Conduzir liberações autorizadas

- Defina conta, ambiente, flag, grupos ou percentuais, janela de observação, amostra mínima, métricas e critérios de avanço, pausa e reversão. Confirme autorização para as mudanças de produção, incluindo limites de automação.
- Registre a configuração inicial. Libere por etapas, como equipe interna, beta e público geral. Verifique quem recebeu a função e compare erros, latência ou métricas do fluxo por grupo. Pause se a configuração efetiva divergir da pretendida ou se faltar telemetria.
- Se o limite for excedido, desative a função conforme autorização e confirme a propagação nas réplicas e a recuperação. Considere sessões ativas, jobs e efeitos persistidos. Se o problema exigir trocar a versão servida, use [progressive-delivery](../progressive-delivery/SKILL.md).
- Serialize alterações concorrentes. Consulte a configuração efetiva após respostas ambíguas antes de repetir uma mudança. Registre responsável, horário, regra e resultado.

## 3. Retirar a flag e entregar

- Quando a decisão de manter ou retirar a função estiver confirmada, verifique versões ainda em execução, consumidores e dependências. Remova o caminho obsoleto e o uso da flag com testes de regressão. Remova a configuração do provedor depois de confirmar que os clientes ativos deixaram de consultá-la.
- Entregue alterações, testes, estado por ambiente, grupos liberados, métricas, procedimento de desativação e prazo de retirada. Informe as operações preparadas ou executadas e verificações pendentes. Em instalações parciais, se alguma skill irmã referenciada não estiver instalada localmente, aplique a verificação mínima equivalente e registre o que ficou fora de escopo ou pendente em vez de falhar.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para liberar um novo cálculo de preço, habilite primeiro para contas internas e confira os resultados de ambos os caminhos. Antes de ampliar, verifique erros e divergências de preço. Se precisar desabilitar, confirme que novos pedidos usam o cálculo anterior e encaminhe pedidos já gravados ao procedimento de reconciliação.

## Skills relacionadas

- [distributed-service-configuration](../distributed-service-configuration/SKILL.md) para distribuir configuração entre serviços.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
