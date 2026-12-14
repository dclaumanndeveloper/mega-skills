---
name: cryptographic-key-lifecycle
description: "Use when inventorying, rotating, or retiring managed encryption keys while preserving access to retained data and backups. Use para inventariar, rotacionar e aposentar chaves de criptografia gerenciadas sem perder acesso ao histórico."
---

# Rotação de chaves criptográficas com KMS

## Parte 1 — Leitura e diagnóstico

1. Identifique o KMS ou HSM, o tipo e a origem das chaves e as integrações que as utilizam. Registre identificadores, versões, aliases, ambientes, regiões, responsáveis e políticas de acesso. Use metadados e logs sanitizados, sem exportar material de chave.
2. Relacione chaves e versões a serviços, dados ativos, réplicas, snapshots, backups e cópias de recuperação. Verifique retenção, retenções legais e quem consegue restaurar os dados em cada destino.
3. Confirme as garantias do provedor para rotação do material sob a mesma chave, troca de chave ou alias e desativação. Determine como cada serviço resolve a chave na leitura. Distinga rotação para novas gravações, reencapsulamento de chaves de dados e recriptografia do conteúdo.

Em **modo somente leitura**, entregue o inventário, o mapa de dependências e o plano de teste. Registre achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Separe as permissões de administrar e usar chaves. Restrinja o uso a identidades, recursos e condições compatíveis com o provedor. Preserve a identidade autorizada de recuperação e habilite auditoria de uso e alterações.
2. Ensaie a rotação em homologação com dados sintéticos produzidos antes e depois da mudança. Verifique pelo mecanismo documentado do provedor que novas gravações usam a chave ou material esperado. Confirme que as leituras antigas, réplicas e rotinas agendadas continuam funcionando.
3. Restaure backups representativos em ambiente isolado. Cubra cada chave ou versão ainda necessária e as combinações relevantes de conta e região. Verifique permissões da identidade de recuperação, descriptografia e integridade do conteúdo restaurado.
4. Se for necessário migrar dados antigos, use operações suportadas, preserve metadados de identificação e contexto criptográfico, e acompanhe lotes, falhas e retomadas. Ensaie a reversão mantendo legíveis os dados gravados nos dois períodos.
5. Aposente uma chave apenas após confirmar a ausência de dependências retidas e validar a restauração. Quando possível, prefira desativação reversível com monitoramento antes de exclusão. Trate destruição como ação irreversível que exige autorização explícita.

## Entrega

Entregue configurações versionadas, evidências de leitura, escrita e restauração, plano de reversão e critérios de aposentadoria. Registre dependências e restaurações pendentes.

Consulte `../secrets-and-credential-management/SKILL.md` para credenciais e `../backup-and-recovery/SKILL.md` para fluxos de restauração. Em instalação parcial, use os procedimentos do provedor e os ensaios equivalentes do projeto.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Ao rotacionar a chave de criptografia de um banco, mantenha a chave antiga para ler dados e backups já existentes, grave os novos dados com a chave nova e teste a leitura de um backup antigo antes de aposentar a anterior.

## Skills relacionadas

- [iot-and-embedded-systems](../iot-and-embedded-systems/SKILL.md) para identidade e chaves por dispositivo em frotas IoT.
