---
name: defensive-red-team
description: Use when reviewing application, API, and infrastructure controls from an adversarial perspective, or running tabletop exercises to evaluate incident detection, escalation, and recovery. Use também para revisão adversarial de controles de aplicação, API e infraestrutura ou exercícios de mesa de resposta a incidentes.
---

# Red team defensivo

Avalie se os controles previstos protegem os ativos críticos e se a equipe consegue detectar, conter e recuperar o serviço diante de um cenário simulado. Use revisão de evidências, verificações defensivas e exercícios de mesa.

## 1. Definir escopo

- Confirme serviços, ambientes, responsáveis, janela e objetivos. Em teste de intrusão contratado, exija autorização por escrito do dono dos sistemas, escopo e regras de engajamento (alvos, técnicas proibidas, horários, contato de emergência e tratamento de dados encontrados) e um relatório com evidências reprodutíveis. Identifique dados críticos, dependências, fronteiras de confiança e controles que precisam ser demonstrados.
- Prepare cenários que descrevam o efeito observado e as decisões esperadas, como acesso indevido a dados de outro tenant, identidade de serviço com privilégios excessivos, operador indisponível ou falha durante a recuperação.
- Use artefatos autorizados e dados sintéticos. Mantenha verificações em modo de leitura, salvo testes defensivos já previstos e autorizados. Conduza a avaliação sem exploração, intrusão, evasão ou desenvolvimento de exploits.

## 2. Revisar aplicações e APIs

- Use [cybersecurity-review](../cybersecurity-review/SKILL.md) para examinar código e configurações. Confronte as regras de autenticação, autorização por recurso, isolamento entre tenants e validação de entradas com o comportamento esperado.
- Verifique integrações, identidade dos serviços, segredos, permissões e trilhas de auditoria. Use testes funcionais existentes ou testes locais que afirmem o comportamento esperado, como negar a um usuário de teste o acesso a um recurso de outro tenant.
- Registre revisão, arquivo, regra ou teste usado. Indique se a evidência mostra uma falha, confirma o controle ou deixa a verificação pendente.

## 3. Simular infraestrutura e resposta

- Revise diagramas, políticas de acesso, classificação dos alertas e procedimentos de recuperação. Em exercício de mesa, apresente sinais fictícios em sequência, com horário, ambiente e impacto. Inclua uma condição de coordenação, como falha de uma dependência ou indisponibilidade do responsável.
- Avalie se o alerta chega ao responsável, se há informação para a triagem, quem pode autorizar a contenção e como o serviço voltaria ao normal. Use [incident-monitoring-setup](../incident-monitoring-setup/SKILL.md), [incident-response](../incident-response/SKILL.md) e [backup-and-recovery](../backup-and-recovery/SKILL.md) para conferir os procedimentos.
- Meça tempos de reconhecimento e escalonamento apenas quando observados. Identifique estimativas e decisões simuladas. Para validar o canal, use sinais sintéticos e um destino de teste autorizado.

## 4. Entregar um relatório único

Inclua escopo, cenários, ativos afetados, evidências sanitizadas e verificações pendentes. Reporte cada achado no esquema mínimo `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, indicando responsável quando conhecido e critério para revalidar (ex. revisão de configuração, teste defensivo ou exercício de mesa). Encaminhe correções de código e dependências para [cybersecurity-remediation](../cybersecurity-remediation/SKILL.md). Em instalações parciais, se alguma skill irmã referenciada não estiver instalada localmente, aplique a verificação mínima equivalente e registre o que ficou fora de escopo ou pendente em vez de falhar.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Revise os testes de isolamento da API e simule um alerta de possível acesso entre tenants usando um evento fictício. Verifique se o alerta identifica o serviço e o responsável e se o procedimento prevê contenção e verificação do impacto. Registre separadamente a evidência do controle de acesso e a prontidão observada no exercício.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
