---
name: editorial-governance-and-release-management
description: "Use when coordinating editorial approval workflows, enforcing publication embargoes and scheduling multichannel content releases across time zones. Use para governança editorial, aprovação de versões, controle de embargos e publicação coordenada em múltiplos canais e fusos horários."
---

# Governança editorial e publicação sob embargo

Para acompanhar erratas e retratações em todos os canais após a publicação, use [editorial-corrections-and-retractions](../editorial-corrections-and-retractions/SKILL.md).

## Parte 1 — Análise e planejamento

1. Inventarie peças, anexos, traduções, versões, canais, contas, públicos e calendário. Identifique conflitos e dependências entre entregas.
2. Compare permissões efetivas com a matriz de autores, revisores, aprovadores e operadores. Defina alçadas, substitutos e revisões jurídicas obrigatórias por território.
3. Registre a fonte do embargo, início, término, janela de publicação e fuso IANA por destino. Resolva horários ambíguos ou inexistentes com o responsável antes de converter para UTC.
4. Verifique se prévias, URLs diretas, caches, feeds e integrações podem expor conteúdo antecipadamente. Documente suporte a cancelamento e limites de reversão.

Em **modo somente leitura**, grave apenas relatórios. Não agende, publique ou altere permissões. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Implemente transições de rascunho para revisão, aprovação, agendamento e publicação por destino. Valide papéis no servidor e registre decisões com autor, data UTC, motivo e hash da versão completa.
2. Exija todas as aprovações e autorização explícita do usuário para a versão, conta, canal e janela antes de automatizar o envio. Ao editar ou revogar, invalide a liberação, cancele filas e agendamentos externos e confirme o cancelamento. Alerte se houver incerteza.
3. Proteja prévias e anexos com controle de acesso. Retenha feeds e caches públicos. Use uma fila interna se a plataforma não permitir revalidar antes da publicação.
4. No disparo, confira novamente versão, autorizações, permissões, relógio e janela. Libere automaticamente apenas após o embargo e o horário agendado, dentro da janela. Bloqueie se faltar evidência.
5. Reserve uma chave única por lançamento, versão e destino. Consulte o provedor após resposta incerta antes de repetir. Limite tentativas, alerte sobre falhas parciais e preserve os sucessos.
6. Confirme visibilidade e IDs remotos. Registre eventos sem segredos. Para reversão autorizada, retire onde possível, invalide caches e informe cópias ou mensagens irrecuperáveis.
7. Em ambiente isolado, simule mudança de fuso sazonal, instante anterior e exato da liberação, revogação, versão alterada, disparo duplicado e falha parcial. Verifique ausência de vazamento e envio único por destino autorizado.

## Entrega

Entregue matriz de aprovação, calendário local e UTC, histórico de versões, estados por canal, testes e plano de reversão. Em revisão ou auditoria completa, gere relatório técnico em `.md` e `.pdf` seguindo project-review-router. Em instalação parcial, use este fluxo e renderize o Markdown em PDF com resumo, evidências, severidade, ações e limites. Confira os arquivos e informe falhas de geração.

### Exemplo

Se a versão 3 foi aprovada para o portal e a newsletter mudou para a versão 4, mantenha a newsletter bloqueada até nova aprovação e autorização.

## Skills relacionadas

- [editorial-content-production](../editorial-content-production/SKILL.md)
- [social-content-publishing](../social-content-publishing/SKILL.md)
- [audiovisual-review-and-approval](../audiovisual-review-and-approval/SKILL.md)
- [press-relations-and-media-kit-production](../press-relations-and-media-kit-production/SKILL.md)
- [content-syndication-and-feed-management](../content-syndication-and-feed-management/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
