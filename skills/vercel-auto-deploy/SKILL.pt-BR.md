---
name: vercel-auto-deploy
description: Use when configuring or maintaining independent Vercel preview and production deployments through Git integration or custom CI. Use também para configurar ou manter deploy automático e previews na Vercel.
---

# Deploy automático na Vercel

Configure o deploy exclusivamente para a Vercel. Confirme equipe, projeto, repositório, diretório raiz, revisão e ambiente a cada implantação.

## 1. Identificar a configuração

- Detecte framework, gerenciador de pacotes, comando de build, saída esperada, integração Git e branch de produção reais. Em monorepo, confirme o diretório raiz e os pacotes compartilhados que a compilação usa.
- Defina previews conforme a política de branches e PRs. Use a branch de produção configurada no projeto. Confira variáveis distintas para Preview e Production e mantenha segredos fora do código, artefatos e logs.

## 2. Escolher o responsável pelo deploy

- Prefira a integração Git para projetos compatíveis. Aproveite CI para testes e use verificações de implantação e proteção de branch quando a política exigir. Respeite a política de previews vindos de forks. Código de origem não confiável deve rodar sem credenciais privilegiadas.
- Use CLI em CI quando o projeto precisar controlar o build ou o fluxo de promoção. Defina um único publicador por ambiente e gatilho. Resolva disparos duplicados com a integração existente antes de ativar o novo workflow.
- Em CI customizado, fixe a versão da CLI, confirme os IDs de organização e projeto e disponibilize o token somente às etapas autenticadas em ambiente protegido. Se usar build prebuilt, puxe configuração e variáveis do ambiente correspondente e confira as limitações documentadas. Serialize promoções para o mesmo destino.

## 3. Verificar e promover

- Verifique build, status do deployment, revisão, URL e smoke tests pertinentes. Para promoção após testes, prepare um deployment de produção sem atribuir os domínios, verifique-o e promova o mesmo deployment autorizado.
- Preserve um deployment de produção válido para rollback. Verifique domínio, estado da atribuição automática após reversão e compatibilidade com mudanças de dados. Ative gatilhos, promova ou reverta produção conforme autorização.
- Entregue configuração, gatilhos, projeto e ambiente verificados, URLs quando disponíveis e instruções de reversão. Registre se o pipeline foi apenas preparado ou efetivamente verificado no destino.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Em um monorepo com Git integrado para `apps/web`, mantenha um único publicador para a branch de produção. Use CI para testar o código e proteja credenciais de deploy de execuções vindas de forks.

- [Integração Git da Vercel](https://vercel.com/docs/git)
- [Deployments na Vercel](https://vercel.com/docs/deployments)

## Skills relacionadas

- [preview-environments](../preview-environments/SKILL.md) para criar ambientes de preview por PR.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
