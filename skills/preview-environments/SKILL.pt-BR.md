---
name: preview-environments
description: Use when creating temporary pull request environments with Docker Compose in CI or deploying isolated remote previews with test data and automatic cleanup. Use também para criar ambientes de preview por PR com Docker Compose no CI ou previews remotos isolados.
---

# Ambientes temporários por pull request

Implemente um ambiente reproduzível para validar o commit de um PR. Use Docker Compose no CI, um preview remoto ou ambos, conforme o projeto.

## 1. Definir escopo e isolamento

- Detecte stack, serviços, comandos de build, provedor de CI, mecanismo de deploy e dependências persistentes. Identifique repositório, PR e SHA. Use um identificador estável por PR e registre o SHA efetivamente implantado.
- Separe redes, bancos, filas, volumes, credenciais e nomes de recursos por execução ou PR, conforme o modo. Use dados de [safe-test-data](../safe-test-data/SKILL.md) e sandboxes para pagamentos, notificações e webhooks. Mantenha acesso de produção fora do ambiente temporário.
- Execute PRs de forks ou código não confiável sem segredos privilegiados. Para previews remotos que precisem de credenciais, reutilize o fluxo de autorização do projeto para o SHA revisado. Separe build não confiável de etapas privilegiadas e valide a origem dos artefatos consumidos.

## 2. Executar no CI com Docker Compose

- Reutilize os arquivos Compose do projeto com overrides de teste quando necessário. Use um nome de projeto exclusivo por execução e evite portas fixas quando houver concorrência.
- Valide a configuração, suba os serviços, espere pela prontidão com timeout, aplique migrations e carregue fixtures no banco temporário. Execute smoke tests e testes de integração pelo ponto de entrada normal. Colete logs sanitizados e resultados antes da limpeza.
- Configure limpeza mesmo após falha ou cancelamento quando o runner permitir. Remova somente recursos identificados como pertencentes à execução. Preserve volumes externos e recursos compartilhados. Em runners persistentes, configure reconciliação dos ambientes órfãos identificados.

## 3. Publicar previews remotos

- Reutilize o provedor e a integração de deploy existentes. Para Vercel, consulte [vercel-auto-deploy](../vercel-auto-deploy/SKILL.md). Defina um publicador por gatilho e inclua banco, filas ou workers temporários quando o fluxo precisar deles.
- Crie ou atualize o preview por PR, serialize operações concorrentes e impeça que um job antigo sobrescreva um SHA mais recente. Verifique URL, controle de acesso, SHA servido, configuração de teste e saúde dos serviços. Se houver falha parcial, consulte o estado antes de repetir.
- Ao fechar o PR, desative o preview e limpe recursos próprios do ambiente conforme a política. Use expiração e reconciliação para eventos perdidos. Confirme vínculo de propriedade antes de remover cada recurso e registre falhas de limpeza. Preserve ambientes compartilhados.

## 4. Validar e entregar

- Verifique criação, atualização de commit, testes, falha de inicialização e limpeza. Teste dois PRs concorrentes ou use simulação quando o provedor não estiver disponível.
- Entregue configurações, comandos, evidências e estado por ambiente. Inclua o SHA validado, resultado dos testes, URL quando disponível, acesso esperado e prazo de expiração. Registre os passos remotos que ficaram pendentes. Em instalações parciais, se alguma skill irmã referenciada não estiver instalada localmente, aplique a verificação mínima equivalente e registre o que ficou fora de escopo ou pendente em vez de falhar.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para um PR que altera uma API e um worker RabbitMQ, suba API, banco, broker e worker no Compose do CI. Aplique migrations com dados sintéticos e confirme que o evento publicado é consumido. Se houver preview remoto, associe a URL ao SHA testado e limpe seus recursos ao fechar o PR.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
