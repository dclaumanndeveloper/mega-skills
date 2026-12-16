---
name: incident-response
description: "Use when triaging service alerts, investigating operational or security incidents, recommending or executing authorized mitigations, verifying recovery, or running the post-incident review and runbooks. Use também para triar alertas, investigar incidentes operacionais ou de segurança, mitigar, comunicar o andamento, validar recuperação, conduzir a revisão pós-incidente sem culpados e escrever runbooks de plantão."
---

# Resposta a incidentes

Investigue o alerta, reduza o impacto dentro do escopo autorizado e confirme a recuperação com sinais observáveis. Mantenha uma linha do tempo com horário e fuso.

**Modo de execução:** em pedidos de revisão ou auditoria, permaneça em modo somente leitura (sem editar arquivos, alterar CI, fazer deploy ou executar mudanças no ambiente) e entregue apenas diagnóstico e plano priorizado. Avance para modo implementação somente quando o pedido autorizar alterações explicitamente.

Para coordenar mensagens entre públicos durante uma crise reputacional, use [crisis-communication-and-reputation-management](../crisis-communication-and-reputation-management/SKILL.md).

## 1. Triar e delimitar o impacto

- Registre origem, horário, ambiente, serviço, versão, dependências e sintomas. Confirme se a falha afeta usuários, processos internos ou a própria coleta. Estime abrangência, duração e gravidade pela política do projeto. Identifique o responsável e o canal de coordenação.
- Consulte métricas, logs e traces conforme [microservices-observability](../microservices-observability/SKILL.md). Correlacione o primeiro sinal com releases, configurações, filas, bancos e dependências externas. Registre evidências e hipóteses com seu grau de confiança. Proteja dados sensíveis e preserve evidências, especialmente em incidentes de segurança.

## 2. Recomendar e executar mitigação

- Escolha a menor ação reversível que reduza o impacto. Informe alvo, efeito esperado, riscos para dados, critérios de sucesso e condições de retorno. Verifique a autorização existente e registre quem autorizou ações que mudem produção. Quando faltar autorização, prossiga com a investigação e deixe a ação indicada como pendente.
- Antes de reverter um deploy, confirme o artefato anterior e a compatibilidade com o banco e os eventos atuais. Use a skill de deploy da plataforma, [Hostinger](../hostinger-auto-deploy/SKILL.md) ou [Vercel](../vercel-auto-deploy/SKILL.md).
- Se for necessário recuperar dados, use [backup-and-recovery](../backup-and-recovery/SKILL.md) para confirmar ambiente, ponto de recuperação, impacto em escritas e validações antes da troca. Se houver vulnerabilidade confirmada no código, use [cybersecurity-remediation](../cybersecurity-remediation/SKILL.md) para preparar e verificar a correção defensiva.
- Mantenha a comunicação do incidente: um responsável pelas atualizações, cadência definida (por exemplo, a cada 30 minutos enquanto houver impacto), mensagem com o que se sabe, o impacto, o que está sendo feito e a próxima atualização, sem especular sobre a causa nem expor dados. Prepare o texto para a página de status e para clientes, e publique somente com autorização explícita, registrando horário e responsável. Encerre com uma mensagem de resolução.
- Execute ações autorizadas em etapas. Registre horário, alvo, resultado e próxima verificação. Se uma operação retornar resultado indeterminado, consulte o estado antes de repetir. Envie comunicações externas somente com autorização explícita.

## 3. Confirmar recuperação

Compare erros, latência e sucesso do fluxo principal com as condições anteriores ao incidente. Confira dependências, filas, integridade de dados e se o alerta resolveu. Observe uma janela compatível com o tráfego e a natureza da falha. Se a mitigação for parcial ou faltar evidência, registre o impacto residual e mantenha o estado em monitoramento.

## 4. Entregar relatório

Inclua resumo, impacto, linha do tempo, hipóteses, ações recomendadas e executadas, verificação e estado final, reportando achados no esquema mínimo `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Registre a causa confirmada quando houver evidência, deixe perguntas em aberto explícitas e vincule ações aos responsáveis quando conhecidos. Em instalações parciais, se alguma skill irmã referenciada não estiver instalada localmente, aplique a verificação mínima equivalente e registre o que ficou fora de escopo ou pendente em vez de falhar.

## 5. Revisão pós-incidente e runbooks

Execute esta etapa depois da recuperação, com os envolvidos e o responsável do serviço. Em pedidos de revisão ou auditoria, entregue apenas o rascunho e o diagnóstico dos runbooks, em modo somente leitura.

- Reconstrua a linha do tempo com os fatos verificados, as hipóteses e as lacunas, e meça o tempo até detectar, responder e recuperar. Analise os fatores contribuintes (detecção, alertas, runbooks, mudanças, dependências, comunicação e decisões tomadas com a informação da hora) em linguagem sobre sistemas e processos, sem atribuir culpa a pessoas. Marque como causa confirmada somente o que tiver evidência e registre o que funcionou e o que foi sorte. Use [slo-and-error-budget](../slo-and-error-budget/SKILL.md) para o impacto no orçamento de erros e [incident-evidence-preservation](../incident-evidence-preservation/SKILL.md) em incidentes de segurança.
- Registre o relatório em um modelo fixo: resumo e impacto (usuários, duração, dados), severidade, linha do tempo, detecção, causa e fatores contribuintes, o que funcionou, ações com dono e prazo, e uma revisão de acompanhamento em 30 dias para confirmar que as ações surtiram efeito. Compartilhe o relatório com quem foi afetado e com a organização, e use a recorrência das causas para priorizar. Transforme as conclusões em ações verificáveis, cada uma com responsável, prazo, critério de conclusão e o risco que reduz. Prefira ações que removam a classe de falha, como automação, limites e testes. Registre-as no rastreador do projeto, acompanhe até a conclusão e confirme o efeito com evidência, como um teste que reproduz a falha ou um alerta que dispara no cenário.
- Escreva ou corrija runbooks para os cenários expostos: sintomas e alertas associados, verificações iniciais, ações seguras e reversíveis em ordem, critérios de escalonamento e como confirmar a recuperação, com identificação das etapas que exigem autorização. Peça a alguém que não os escreveu para executá-los em ambiente isolado, corrija o que confundiu ou falhou e vincule cada alerta acionável ao seu runbook ([incident-monitoring-setup](../incident-monitoring-setup/SKILL.md)).

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se erros aumentarem após um deploy, compare as versões e valide se uma migration tornou a anterior incompatível. Se a reversão for compatível e autorizada, execute-a e confirme o fluxo principal, a taxa de erros e o processamento da fila. Se a causa ainda estiver em investigação, registre a recuperação do serviço e a hipótese separadamente. Depois da recuperação, registre por que o alerta disparou tarde, crie a ação de ajustar o limite e um teste de carga e escreva um runbook para esvaziar a fila com segurança.

## Skills relacionadas

- [data-incident-response](../data-incident-response/SKILL.md) para tratar incidentes com dados publicados.
- [stakeholder-communication-and-status-reporting](../stakeholder-communication-and-status-reporting/SKILL.md) para a comunicação com partes interessadas fora de incidentes.
- [on-call-and-operational-readiness](../on-call-and-operational-readiness/SKILL.md) para plantão, escalonamento e prontidão operacional.
- [ransomware-readiness-and-response](../ransomware-readiness-and-response/SKILL.md) para incidentes de ransomware.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
