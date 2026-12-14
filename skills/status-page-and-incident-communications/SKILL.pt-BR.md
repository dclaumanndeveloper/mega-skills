---
name: status-page-and-incident-communications
description: "Use when operating a service status page with components, subscriptions, incident updates, and scheduled maintenance. Use para operar páginas de status com componentes, assinaturas, incidentes e manutenções programadas."
---

# Páginas de status e comunicação de incidentes

## Parte 1 — Leitura e planejamento

Mapeie componentes visíveis ao público, dependências, responsáveis por incidentes, assinantes e janelas de manutenção. Defina impacto por componente, ciclo do incidente, responsáveis por publicação e cadência de comunicação. Em modo somente leitura, entregue o mapa de componentes e o fluxo.

## Parte 2 — Implementação e validação

1. Configure a página e teste preferências de assinaturas, agendamento de manutenção, fusos e acessibilidade. Mantenha a página e o caminho de publicação emergencial independentes do serviço monitorado quando viável.
2. Relacione sinais a identificadores de componentes e rascunhos deduplicados. Exija autorização explícita para publicação e notificações aos assinantes. Registre escopo real, fatos verificados, horário da próxima atualização e evidência de recuperação. Preserve histórico e evite expor identificadores internos e logs sensíveis.
3. Ensaie em uma página privada: abra um rascunho, atualize impacto parcial, agende manutenção, valide recuperação e encerre. Confirme que alertas duplicados e janelas vencidas não publicam nem notificam duas vezes. Entregue configuração, fluxo de rascunhos, permissões e evidências.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Simule uma falha regional, prepare a atualização para o componente afetado e confirme que um alerta duplicado não notifica assinantes novamente.

- [incident-monitoring-setup](../incident-monitoring-setup/SKILL.md)
- [incident-response](../incident-response/SKILL.md)

Em instalação parcial, use verificações equivalentes e registre as pendências.
