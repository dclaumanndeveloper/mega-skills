---
name: native-desktop-application-development
description: "Use when building or reviewing native desktop applications with WPF, WinUI 3, SwiftUI/AppKit on macOS, or Qt Widgets/QML, including frozen windows, unsaved documents, and OS integrations. Use para desenvolver ou revisar apps desktop nativos com WPF, WinUI 3, SwiftUI/AppKit no macOS ou Qt Widgets/QML, incluindo travamentos de janela, documentos sem salvar e integrações com o sistema."
---

# Desenvolvimento de aplicativos desktop nativos

Para desenvolvimento na linguagem Python, tipagem e async, use [python-development-and-typing](../python-development-and-typing/SKILL.md).

## Parte 1 — Leitura e avaliação

1. Inspecione arquivos do projeto, dependências, alvos de build e CI. Registre o framework, versões de sistema e arquiteturas de CPU suportadas, jornadas críticas e ferramentas necessárias para cada alvo.
2. Mapeie os ciclos de vida do aplicativo, das janelas e dos documentos. Identifique quem controla o estado da interface, onde as tarefas rodam e o que acontece com dados não salvos ao fechar, encerrar ou interromper uma operação.
3. Para um app novo, escolha o framework considerando integrações com o sistema, acessibilidade, distribuição e experiência da equipe. Valide a integração de maior risco em um build pequeno para cada plataforma suportada antes de adotar o framework.
4. Em pedidos de revisão, trabalhe em modo somente leitura. Entregue achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada` e registre as plataformas e jornadas verificadas.

## Parte 2 — Implementação

| Framework | Pontos de integração |
| --- | --- |
| WPF / WinUI 3 | Use o dispatcher para atualizar a interface e conecte comandos, eventos de janela e semântica do UI Automation pelo framework. |
| SwiftUI / AppKit no macOS | Atualize a interface no ator principal. Use cenas ou grupos de documentos e adicione adaptadores de AppKit para comportamentos nativos quando necessário. |
| Qt Widgets / QML | Mantenha objetos visuais na thread da interface. Use sinais enfileirados entre threads e vincule a propriedade dos objetos ao ciclo de vida da janela ou do documento. |

- Implemente primeiro uma jornada completa. Mantenha a lógica de negócio testável fora da interface e isole os serviços de plataforma onde o comportamento divergir.
- Execute tarefas bloqueantes fora da thread da interface. Permita cancelamento, mostre o progresso quando puder medi-lo e descarte resultados atrasados após cancelar, trocar de documento ou fechar a janela.
- Defina o que acontece quando importar, salvar e fechar se sobrepõem. Preserve edições se o salvamento falhar, prepare a importação antes de aplicá-la e use substituição atômica onde houver suporte para documentos gerenciados pelo app. Confirme o salvamento antes de remover o indicador de alterações pendentes.
- Use diálogos, atalhos, navegação por foco e APIs de acessibilidade do framework. Solicite apenas o acesso necessário para associações de arquivos ou outras integrações com o sistema.

## Validação e entrega

- Teste a jornada crítica no build instalável de cada sistema suportado. Inclua teclado, leitor de tela, escala e diferenças relevantes de monitor, caminhos e idioma.
- Exercite entradas grandes, cancelamento e nova tentativa, fechamento durante processamento e falhas ao salvar. Confirme que a interface responde, que resultados atrasados não alteram documentos fechados ou substituídos e que falhas de gravação preservam a última versão salva.
- Entregue alterações, comandos de build e uma matriz com sistema operacional, arquitetura, versão do framework, jornada e resultado. Registre verificações pendentes, incluindo builds assinados ou empacotados que não puderam ser testados.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Um editor de documentos em Qt trava na importação e às vezes perde edições ao fechar. Mova o processamento para uma thread de trabalho, aplique o resultado validado na thread da interface apenas enquanto a operação e o documento continuarem ativos e defina como salvar, descartar ou cancelar o fechamento durante a importação. Em cada sistema suportado, feche durante uma importação grande, repita com uma falha de salvamento e confirme que o resultado atrasado não altera o documento e que a cópia salva continua intacta.

Use [Persistência e recuperação de dados locais](../desktop-local-data-and-recovery/SKILL.md) para bancos embarcados, durabilidade de arquivos e restauração. Use [Auditoria e correção de acessibilidade desktop](../desktop-accessibility-audit-and-remediation/SKILL.md) para auditorias com teclado e tecnologias assistivas da plataforma. Use [Observabilidade de aplicativos desktop](../desktop-app-observability/SKILL.md) para diagnosticar abertura, travamentos e falhas em produção. Use [Distribuição de aplicativos desktop nativos](../desktop-release-and-distribution/SKILL.md) para empacotamento, assinatura e distribuição em etapas. Use [Testes de ponta a ponta para desktop](../desktop-end-to-end-testing/SKILL.md) para automatizar jornadas no app instalado e na interface nativa do sistema. Para Electron, Tauri e extensões de navegador, use [Aplicativos desktop e extensões de navegador](../desktop-and-browser-extension-development/SKILL.md). Em uma instalação parcial, aplique verificações mínimas equivalentes e registre o que ficou pendente.
