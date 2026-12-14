---
name: desktop-accessibility-audit-and-remediation
description: "Use when auditing or fixing native desktop accessibility in Windows, macOS, or Linux apps, including lost keyboard focus, missing screen reader announcements, and inaccessible custom controls. Use ao auditar ou corrigir acessibilidade desktop nativa no Windows, macOS ou Linux, incluindo perda de foco, anúncios ausentes e controles personalizados inacessíveis."
---

# Auditoria e correção de acessibilidade desktop

## Parte 1 — Leitura e auditoria

1. Identifique o build empacotado, framework, versões de sistema suportadas, jornadas críticas e requisitos de acessibilidade aplicáveis. Registre a tecnologia assistiva, sua versão, as configurações do sistema e as combinações disponíveis para teste.
2. Execute cada jornada crítica primeiro só com o teclado e depois com o leitor de tela da plataforma. Inspecione a árvore de acessibilidade e os eventos relevantes para explicar divergências.

| Plataforma | Leitor de tela e interface de acessibilidade |
| --- | --- |
| Windows | Narrador ou NVDA, com inspeção de UI Automation. |
| macOS | VoiceOver, com Accessibility Inspector e a árvore de acessibilidade do macOS. |
| Linux | Orca quando suportado, com inspeção de AT-SPI no ambiente gráfico alvo. |

3. Verifique ordem de navegação, foco visível, menus, atalhos, entrada e saída de diálogos e transições entre janelas. Confirme nomes, papéis, valores, estados e ações dos controles padrão e personalizados. Exercite mensagens de validação, progresso e alterações assíncronas. Verifique o uso com tamanhos de texto, escalas e modos de contraste suportados.
4. Em pedidos de revisão, entregue `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Inclua plataforma, build, configurações, etapas, comportamento esperado e observado e impacto na tarefa. Mantenha o projeto em modo somente leitura.

## Parte 2 — Correção e verificação

1. Prefira controles nativos e APIs de acessibilidade do framework. Exponha a semântica e as ações de controles personalizados pelo provedor de acessibilidade do framework. Mantenha atalhos, navegação por teclado e estados acessíveis sincronizados com a interface visual.
2. Defina o foco inicial ao abrir o diálogo e devolva-o ao controle que o abriu. Se esse controle sumiu ou não puder receber foco, escolha um destino lógico na janela proprietária. Teste confirmação, cancelamento e conclusão assíncrona, inclusive ao sair da janela e voltar.
3. Associe uma mensagem de erro persistente ao campo. Notifique a tecnologia assistiva sobre mudanças relevantes e verifique se cada novo erro pode ser encontrado e é anunciado sem repetições ou saltos inesperados de foco. Exercite respostas atrasadas depois de mover o foco ou fechar o diálogo.
4. Adicione testes de regressão para foco observável, propriedades nativas de acessibilidade ou eventos. Use [Testes de ponta a ponta para desktop](../desktop-end-to-end-testing/SKILL.md) para automatizar o build instalado. Repita a jornada real com teclado e leitor de tela nas combinações suportadas e registre separadamente as que ficaram sem verificação.

## Entregáveis

Entregue achados priorizados, correções e uma matriz com sistema, framework, tecnologia assistiva, jornada, método e resultado. Limite declarações de conformidade aos requisitos aplicáveis e às evidências coletadas. Em uma instalação parcial, aplique verificações mínimas equivalentes e registre as pendências.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

No editor de configurações de um app Qt empacotado, abra um diálogo pelo teclado, envie um valor inválido e confirme que o leitor de tela anuncia o erro e que o campo continua alcançável. Cancele e confirme que o foco retorna ao controle que abriu o diálogo. Repita com esse controle removido e verifique se o foco chega ao próximo controle lógico na janela principal.
