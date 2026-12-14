---
name: security-audit-logging
description: "Use when designing or auditing security event trails for privileged actions, access decisions, and sensitive data operations. Use para criar ou revisar trilhas de auditoria de ações privilegiadas, decisões de acesso e operações com dados sensíveis."
---

# Trilhas de auditoria para ações sensíveis

## Parte 1 — Leitura e diagnóstico

1. Inventarie operações que precisam de evidência, como autenticação, mudanças de permissão, exportações e ações administrativas. Identifique a fonte autorizada de cada evento e inclua ações delegadas, automações, lotes e operações assíncronas.
2. Monte uma matriz de ação, ator, alvo, resultado, fonte e retenção. Diferencie tentativa, recusa, erro, resultado incerto e sucesso confirmado. Defina quais campos são necessários para investigar e quais devem ser excluídos por conter dados pessoais ou segredos.
3. Trace a entrega do evento até o armazenamento e a consulta. Identifique permissões de escrita, leitura e administração, lacunas de cobertura e pontos de perda. Defina para cada ação crítica se ela deve ser bloqueada quando o registro durável estiver indisponível ou se uma operação degradada é autorizada.

Em **modo somente leitura**, entregue a matriz, a cobertura observada e um plano priorizado. Registre achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Emita eventos estruturados com esquema versionado, identificador estável, horário UTC do evento, origem, ator autenticado, conta ou locatário quando aplicável, ação, alvo, resultado e identificador de correlação. Preserve o vínculo entre ator e identidade delegada. Registre o horário de ingestão separadamente quando houver coleta assíncrona.
2. Use uma lista explícita de campos permitidos e serialize valores como dados estruturados. Exclua senhas, tokens, cookies, payloads completos e informações pessoais sem finalidade definida. Aplique a mesma política a erros, reenvios e filas de falhas.
3. Acople eventos obrigatórios de sucesso à confirmação da operação com persistência atômica quando suportada, por exemplo via outbox transacional. Registre recusas e falhas em um caminho que sobreviva ao rollback da operação principal. Trate entregas repetidas com identificador estável, reenvios limitados e reconciliação. Monitore atraso, lacunas e filas de falhas.
4. Centralize os eventos com menor privilégio e separe escrita, consulta e administração. Proteja contra alteração indevida com armazenamento de somente acréscimo ou controles equivalentes adequados ao projeto. Configure retenção, exclusão autorizada e auditoria dos acessos aos registros.
5. Use dados sintéticos para rastrear ações bem-sucedidas, recusadas e delegadas, incluindo tarefas assíncronas. Simule indisponibilidade do coletor, perda de confirmação de entrega, duplicação e reinício. Comprove o comportamento acordado para ações críticas, a recuperação dos eventos e a ausência de segredos em logs e filas. Verifique a recusa de alteração e leitura por identidades sem permissão.

## Entrega

Entregue a matriz de cobertura, o esquema, as configurações de acesso e retenção, as evidências de teste e o procedimento para recuperar entregas. Registre lacunas e controles ainda não verificados.

Consulte `../incident-monitoring-setup/SKILL.md` para alertas e `../incident-response/SKILL.md` para investigação e recuperação. Em instalação parcial, use os mecanismos equivalentes do projeto.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para ações administrativas, registre ator, alvo, resultado e origem de cada concessão de permissão e exportação, diferencie tentativa, recusa e sucesso, grave o evento junto da operação, proteja o armazenamento contra alteração e bloqueie a ação crítica se o registro não puder ser gravado.

## Skills relacionadas

- [security-detection-engineering](../security-detection-engineering/SKILL.md) para criar detecções a partir dos logs.
