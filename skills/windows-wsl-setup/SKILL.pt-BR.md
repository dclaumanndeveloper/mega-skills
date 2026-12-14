---
name: windows-wsl-setup
description: Use when installing WSL on Windows, diagnosing an existing WSL distribution, migrating from WSL 1 to WSL 2, or configuring Git, Docker, and VS Code for WSL development. Use também para diagnosticar WSL no Windows, instalar distribuições e configurar Git, Docker e VS Code.
---

# Ambiente de desenvolvimento com WSL no Windows

Use o fluxo de instalação ou diagnóstico conforme o estado do computador. Identifique em cada etapa onde executar os comandos: PowerShell no Windows ou terminal da distribuição Linux.

**Modo de execução:** em pedidos de revisão ou auditoria, permaneça em modo somente leitura (sem editar arquivos, alterar CI, fazer deploy ou executar mudanças no ambiente) e entregue apenas diagnóstico e plano priorizado. Avance para modo implementação somente quando o pedido autorizar alterações explicitamente.

## 1. Verificar o ambiente

- Confirme a versão do Windows, disponibilidade de virtualização, permissões e políticas aplicáveis. No PowerShell, consulte `wsl --status`, `wsl --version` e `wsl --list --verbose` quando disponíveis. Se um comando faltar, use a ajuda da versão instalada e verifique os pré-requisitos oficiais.
- Identifique a distribuição desejada, versões das instalações existentes, dados relevantes e ferramentas que o projeto pede. Preserve configurações individuais e nunca exponha credenciais.

## 2. Instalar ou corrigir

| Situação | Ação |
| --- | --- |
| Instalação nova | Consulte `wsl --list --online` e execute `wsl --install -d <Distribuição>` no PowerShell com elevação quando exigida. Use a distribuição indicada pelo projeto ou Ubuntu LTS como escolha padrão. Se houver reinício pendente, preserve o trabalho em andamento, registre o ponto de retomada e reinicie somente quando autorizado. Depois abra a distro, conclua a criação do usuário Linux e confira a versão com `wsl --list --verbose`. |
| Distro existente em WSL 1 | Verifique se o WSL 2 é necessário e suportado. Confirme espaço livre e prepare um backup exportado com `wsl --export`, em local protegido fora da distro. Verifique o resultado do backup antes de converter com `wsl --set-version <Distribuição> 2`. `wsl --set-default-version 2` afeta instalações futuras. |
| Instalação com erro | Colete o erro e localize a camada afetada: Windows, virtualização, WSL, distro, rede, disco ou ferramenta. Compare com a documentação para a versão. Prefira uma correção reversível. Antes de encerrar o WSL ou reiniciar o Windows, confirme que a interrupção é autorizada e preserve trabalho em execução. |

Se a conversão falhar, conserve a distribuição e o backup. Investigue a causa e, se precisar testar recuperação, use uma distro importada com nome distinto e verifique os arquivos antes de trocar o ambiente. A remoção de uma distribuição apaga seus dados e exige autorização explícita.

## 3. Configurar as ferramentas

- **Git:** verifique `git --version` dentro da distro e use o gerenciador apropriado se precisar instalá-lo. Configure identidade e autenticação conforme o projeto. Prefira o sistema de arquivos Linux para repositórios usados principalmente por processos Linux. Siga `.gitattributes` e as convenções existentes.
- **Docker:** identifique o backend usado pelo projeto. Para Docker Desktop, habilite o backend WSL 2 e a integração para a distro específica nas configurações do Windows. Dentro da distro, confirme o contexto com `docker context show` e a conexão com `docker version`. Se já existir um daemon Linux, identifique qual deve atender o projeto e preserve seus dados. Evite exposição do socket ou da API Docker a redes desnecessárias.
- **VS Code:** instale ou habilite a extensão WSL no VS Code do Windows. A partir do diretório do projeto na distro, use `code .`. Confirme o indicador remoto com o nome da distro e verifique que o terminal integrado executa comandos no Linux.
- **Dependências do projeto:** instale runtimes e ferramentas pelas versões e instruções do repositório. Para ajustes em `.wslconfig` ou `/etc/wsl.conf`, preserve as configurações existentes e documente o alcance da mudança.

## 4. Verificar e entregar

Confirme que a distro inicia com a versão e o usuário esperados. Verifique Git, Docker e VS Code quando incluídos no escopo. Rode um comando de desenvolvimento do projeto quando disponível. Registre distribuição, versão, ferramentas verificadas e pendências de reinício, permissão ou política, reportando problemas no esquema mínimo `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para configurar um ambiente de desenvolvimento no Windows, instale o WSL 2 com uma distribuição, mantenha os projetos no sistema de arquivos do Linux, configure Git, Docker e VS Code e confirme que o projeto compila lá.

### Referências oficiais

- [Instalação do WSL](https://learn.microsoft.com/windows/wsl/install)
- [Comandos do WSL](https://learn.microsoft.com/windows/wsl/basic-commands)
- [Diagnóstico do WSL](https://learn.microsoft.com/windows/wsl/troubleshooting)
- [Docker Desktop com WSL](https://docs.docker.com/desktop/features/wsl/)
- [VS Code com WSL](https://code.visualstudio.com/docs/remote/wsl)
