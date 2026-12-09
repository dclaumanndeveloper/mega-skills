---
name: dependency-update-automation
description: "Use when automating routine dependency updates or planning major-version migrations. Use ao configurar atualizações de dependências ou implementar migrações com mudanças incompatíveis."
---

# Atualização automatizada de dependências

## Parte 1 — Leitura e planejamento

1. Leia manifests, lockfiles, imagens base e referências de ações do CI. Identifique os ecossistemas, a configuração existente de Renovate ou Dependabot e quem mantém cada grupo de dependências.
2. Inventarie versões sem suporte e dependências acopladas. Classifique as atualizações pelo impacto observado nas notas de release, na compatibilidade com runtimes e nos contratos consumidos. Identifique o que pode ser agrupado e o que exige revisão individual.
3. Defina frequência, limite de PRs, verificações obrigatórias e critérios de merge conforme a política do projeto. Para mudanças incompatíveis, mapeie a sequência de versões, os pontos de integração afetados e as condições de reversão.
4. Entregue o inventário priorizado, a estratégia de atualização e os critérios de aceite. Em pedidos de auditoria, encerre nesta etapa.

## Parte 2 — Implementação e testes

1. Reutilize o automatizador existente quando atender ao escopo. Configure os ecossistemas e diretórios suportados, limite o volume de PRs e agrupe apenas atualizações que façam sentido revisar juntas. Mantenha atualizações incompatíveis em PRs específicos.
2. Em atualizações rotineiras, regenere os lockfiles com o gerenciador do projeto, revise alterações transitivas e valide a instalação limpa. Execute os testes relevantes para a dependência, incluindo build da imagem ou validação do workflow quando aplicáveis.
3. Para versões principais, siga o guia de migração do mantenedor, verifique pré-requisitos e aplique as mudanças de código ou configuração necessárias. Atualize em etapas quando houver versões intermediárias obrigatórias. Valide integrações afetadas, compatibilidade de dados e o plano de reversão.
4. Respeite as proteções de branch e as verificações do CI. Configure merge automático apenas para classes autorizadas pela política, com os checks exigidos aprovados. Restrinja as permissões do bot e mantenha as credenciais do registro fora dos PRs e dos logs.
5. Teste a configuração em modo de simulação quando disponível. Valide o agrupamento, a abertura separada de mudanças incompatíveis e o comportamento diante de falha no CI. Entregue as alterações, as evidências e as atualizações que ficaram pendentes.

### Exemplo

Para atualizar uma biblioteca com mudança incompatível, agrupe as atualizações de baixo risco, migre a maior em um PR separado com as correções necessárias e rode a suíte completa antes de mesclar.

## Skills relacionadas

- [dependency-license-compliance](../dependency-license-compliance/SKILL.md) para verificar mudanças nas licenças.
- [automated-regression-testing](../automated-regression-testing/SKILL.md) para validar os efeitos das atualizações.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
