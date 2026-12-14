---
name: desktop-end-to-end-testing
description: "Use when automating user journeys on an installed Windows, macOS, or Linux desktop app, or diagnosing flaky GUI tests involving focus, native file dialogs, multiple windows, or relaunch. Use para automatizar testes de ponta a ponta em apps desktop instalados no Windows, macOS ou Linux e diagnosticar testes instáveis de foco, diálogos nativos, múltiplas janelas ou reabertura."
---

# Testes de ponta a ponta para aplicativos desktop

## Parte 1 — Leitura e planejamento

1. Identifique framework, formatos de pacote, versões e arquiteturas suportadas, comandos de teste e sessões gráficas disponíveis. Mapeie as interações entre o aplicativo e o sistema operacional.
2. Liste as jornadas críticas e os resultados observáveis. Determine quais etapas exigem o app instalado, como associações de arquivo, diálogos nativos, foco de janela, atalhos e restauração do estado persistido.
3. Escolha uma ferramenta que alcance todos os controles da jornada. Avalie UI Automation no Windows, testes de interface com XCTest ou APIs de acessibilidade no macOS e AT-SPI no Linux. Para Qt, confirme que a ferramenta alcança os controles do app e os diálogos do sistema no build empacotado. Verifique a compatibilidade com o servidor gráfico, o sandbox e as permissões necessárias.
4. Em pedidos de revisão, entregue a matriz de cobertura e os achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Mantenha o projeto e o CI em modo somente leitura.

## Parte 2 — Implementação e validação

1. Instale ou extraia o artefato da revisão em teste. Registre a identificação do artefato e da execução, sistema, arquitetura, versão da ferramenta e tipo de sessão interativa. Use um perfil novo quando viável e isole arquivos e configurações por teste. Execute testes paralelos em sessões gráficas separadas ou execute-os em série na mesma sessão.
2. Selecione controles por identificadores estáveis de acessibilidade, papéis ou nomes. Vincule as ações à janela esperada e à janela que abriu o diálogo. Aguarde um sinal observável de prontidão com tempo limite e confirme o foco antes de enviar atalhos ou texto. Use uma sessão gráfica dedicada para interações que dependem de entrada real.
3. Execute uma jornada que atravesse processos. Teste abertura, salvamento e cancelamento em diálogos nativos quando aplicável. Feche o app, confirme que o processo encerrou e reabra com o mesmo perfil isolado. Verifique se um valor único inserido pela interface foi persistido. Confira o resultado na interface e no arquivo quando o formato permitir.
4. No CI, separe instalação, prontidão da sessão, execução e coleta de evidências. Preserve a primeira falha e diferencie falhas do produto, do teste e da infraestrutura. Use novas tentativas para diagnóstico e reprove a verificação obrigatória se um teste obrigatório falhar na primeira tentativa. Se um sistema ou interação não for suportado no CI, registre a lacuna e informe separadamente qualquer validação manual.
5. Em caso de falha, capture a janela ativa e sua proprietária, uma captura de tela, a árvore de acessibilidade quando disponível, os logs do app e os metadados do executor. Use dados de teste. Após coletar as evidências, encerre os processos iniciados e remova arquivos e perfis da execução.

## Entregáveis

Entregue testes, comandos, a matriz de sistemas e artefatos, resultados do CI e lacunas de cobertura. Use [Testes automatizados e regressão](../automated-regression-testing/SKILL.md) para verificações obrigatórias de merge. Para alterar comportamento nativo da interface, use [Desenvolvimento de aplicativos desktop nativos](../native-desktop-application-development/SKILL.md). Em uma instalação parcial, aplique verificações mínimas equivalentes e registre o que ficou pendente.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Inicie um editor Qt empacotado em um perfil descartável. Use o atalho Abrir, confirme o foco no diálogo nativo do editor, abra um arquivo de teste, salve uma edição única, encerre e reabra. Confira a edição na interface e no arquivo em cada sistema suportado. Se outra janela tomar o foco, capture a janela ativa e a árvore de acessibilidade antes de repetir para diagnóstico.
