---
name: hostinger-auto-deploy
description: Use when configuring or maintaining independent automatic deployments to Hostinger shared hosting or a Hostinger VPS. Use também para configurar ou manter deploy automático na Hostinger hPanel ou VPS.
---

# Deploy automático na Hostinger

Configure um pipeline exclusivo da Hostinger com gatilhos, credenciais, validações e reversão próprios. Confirme conta, site, domínio, ambiente, revisão e caminho de destino antes de ativar o deploy.

## 1. Identificar o alvo

- Detecte stack, comando de build, diretório do artefato, runtime, serviços persistentes e migrations. Confirme pelo plano ou configuração se o destino é hPanel ou VPS. Se o tipo permanecer ambíguo, confirme antes de editar a configuração de deploy.
- Verifique suporte a runtime, Git, SSH ou SFTP no plano real. Para apps Node.js hospedados, use o fluxo gerenciado quando disponível. Para sites estáticos ou PHP, confirme o document root do domínio ou subdiretório exato. Preserve uploads, configurações, segredos, dados e arquivos de outros sites.

## 2. Configurar o pipeline

- Use integração de deploy do plano quando adequada. Para CI externo, valide o build e os testes, identifique o artefato pelo commit e execute deploy a partir de branch ou tag autorizada. Serialize implantações para o mesmo destino. Mantenha segredos em armazenamento protegido, com credenciais de escopo mínimo e verificação da chave do host para SSH ou SFTP. Restrinja credenciais de produção a código revisado.
- No hPanel, publique somente o artefato esperado e preserve arquivos compartilhados. Se a plataforma permitir, prepare a versão antes de ativar. Em sincronização direta, faça backup verificado, inspecione a lista de mudanças e aplique remoções somente a arquivos comprovadamente gerenciados pelo pipeline.
- No VPS, reutilize o gerenciador de processos ou Compose do projeto. Prepare uma release separada com artefato versionado e configuração protegida. Valide antes da troca, ative a release por troca atômica quando suportada e mantenha o artefato anterior. Se usar Compose, fixe imagens por versão ou digest, preserve volumes e registre como voltar à revisão anterior.
- Planeje migrations conforme compatibilidade com as versões anterior e nova. Preserve os dados. Se a reversão do código depender de recuperação do banco, descreva essa dependência no plano.

## 3. Verificar

Valide configuração, build e testes. Em destino autorizado, confira TLS, rota de saúde ou fluxo principal, assets, logs e revisão servida. Teste a recuperação em ambiente apropriado. Registre gatilho, artefato, destino, resultado, reversão e pendências. Ative gatilhos ou execute deploy de produção apenas dentro do escopo autorizado.

## Entrega

Entregue o pipeline configurado, a evidência de que a versão publicada é a esperada, o caminho de reversão e as verificações que ficaram pendentes.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se o domínio usa um subdiretório que contém uploads, confirme o caminho e mantenha os uploads fora do conjunto de arquivos gerenciados. Se o teste pós-deploy falhar, restaure somente a release anterior sem sobrescrever dados recebidos desde o backup.
