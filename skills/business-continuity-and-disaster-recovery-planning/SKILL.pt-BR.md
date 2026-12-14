---
name: business-continuity-and-disaster-recovery-planning
description: "Use when planning business continuity and disaster recovery for services and the organization: impact analysis, recovery objectives per service, continuity and recovery plans, communication, and recurring exercises. Use para planejar continuidade de negócio e recuperação de desastres de serviços e da organização: análise de impacto, objetivos de recuperação por serviço, planos de continuidade e recuperação, comunicação e exercícios recorrentes."
---

# Continuidade de negócio e recuperação de desastres

Esta skill trata do **plano de nível organizacional e por serviço para continuar operando após um desastre**. A mecânica de cópias e de restauração fica em [backup-and-recovery](../backup-and-recovery/SKILL.md), a arquitetura de failover em [multi-region-architecture](../multi-region-architecture/SKILL.md), a condução do evento em [incident-response](../incident-response/SKILL.md), testes de falha em [service-resilience-testing](../service-resilience-testing/SKILL.md) e a prova de controles para auditoria em [security-compliance-controls-and-evidence](../security-compliance-controls-and-evidence/SKILL.md).

## Parte 1 — Leitura e planejamento

1. Liste os processos de negócio e os serviços que os sustentam, com o responsável de cada um. Faça a análise de impacto: o que para, quanto custa por hora de interrupção (receita, multas, reputação, segurança de pessoas) e a partir de quando o dano se torna inaceitável.
2. Defina para cada serviço o tempo máximo de interrupção, o RTO e o RPO, e classifique em camadas (crítico, importante, tolerante). Os objetivos vêm do negócio e orientam o investimento; não os derive do que a infraestrutura atual consegue.
3. Mapeie dependências: outros serviços, fornecedores, dados, chaves, DNS, identidade, pessoas com conhecimento exclusivo, locais e contratos. Procure pontos únicos de falha e dependências circulares na recuperação (a ferramenta de recuperação depende do que caiu).
4. Liste os cenários plausíveis (perda de região ou de provedor, ransomware, erro humano em larga escala, indisponibilidade de fornecedor, perda de pessoal-chave, desastre físico) e quais já têm resposta.

Em **modo somente leitura**, entregue os achados sobre o plano de continuidade existente no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar o projeto.

## Parte 2 — Implementação e validação

1. Escolha a estratégia por camada de serviço (restauração a partir de cópia, espera morna, ativo-passivo ou ativo-ativo), pesando custo e objetivos, e registre o que fica sem cobertura por decisão consciente.
2. Escreva os planos: continuidade (como o negócio opera degradado, com procedimentos manuais e prioridades) e recuperação técnica por serviço (ordem de restauração, passos, responsáveis, verificações e critérios de retorno). Guarde-os fora da infraestrutura que pode cair e mantenha cópia impressa ou offline dos contatos e acessos de emergência.
3. Defina a governança do evento: quem declara o desastre, quem comanda, árvore de contatos, canais alternativos de comunicação, decisões que exigem alçada e como informar clientes, parceiros e autoridades dentro dos prazos legais.
4. Teste os planos em níveis crescentes: leitura em mesa (tabletop) com os decisores, restauração de um serviço em ambiente isolado, e exercício de failover em janela autorizada. Meça o tempo e a perda de dados reais contra RTO e RPO, conforme [backup-and-recovery](../backup-and-recovery/SKILL.md).
5. Registre lacunas, corrija e reteste. Atualize os planos a cada mudança relevante de arquitetura, fornecedor ou organização, e ao menos uma vez por ano, e mantenha o histórico dos exercícios como evidência.

## Entrega

Entregue a análise de impacto, os objetivos por camada de serviço, o mapa de dependências, a estratégia e o plano de continuidade e de recuperação, a governança do evento, o calendário e os resultados dos exercícios e a lista de lacunas com responsáveis e prazos.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para um sistema de pedidos classificado como crítico, com RTO de 1 hora e RPO de 5 minutos, escreva o plano de failover para a região secundária, faça um exercício de mesa com a diretoria, execute a restauração em ambiente isolado, meça 95 minutos e priorize a automação do passo mais lento.

## Skills relacionadas

- [backup-and-recovery](../backup-and-recovery/SKILL.md) para cópias, restauração e medição de RTO e RPO.
- [multi-region-architecture](../multi-region-architecture/SKILL.md) para a arquitetura de failover entre regiões.
- [incident-response](../incident-response/SKILL.md) para conduzir o evento quando o desastre ocorre.
- [service-resilience-testing](../service-resilience-testing/SKILL.md) para testar falhas de dependências de forma controlada.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
