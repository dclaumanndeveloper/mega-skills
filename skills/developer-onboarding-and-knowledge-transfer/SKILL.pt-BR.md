---
name: developer-onboarding-and-knowledge-transfer
description: "Use when onboarding people to a codebase or team, or transferring knowledge when someone leaves or a system changes hands: environment setup, documentation, first tasks, mentoring, and reducing key-person risk. Use para integrar pessoas a uma base de código ou equipe e transferir conhecimento quando alguém sai ou um sistema muda de mãos: ambiente, documentação, primeiras tarefas, mentoria e redução da dependência de pessoas-chave."
---

# Onboarding de desenvolvedores e transferência de conhecimento

Esta skill trata da **integração de pessoas e da continuidade do conhecimento**. Onboarding de agentes de IA em um repositório fica em [agent-project-onboarding](../agent-project-onboarding/SKILL.md), o ambiente reproduzível em [reproducible-development-environments](../reproducible-development-environments/SKILL.md), a documentação em [technical-documentation-and-maintenance](../technical-documentation-and-maintenance/SKILL.md), o catálogo de serviços e responsáveis em [service-catalog-and-ownership](../service-catalog-and-ownership/SKILL.md) e a desativação de sistemas em [system-decommissioning](../system-decommissioning/SKILL.md).

## Parte 1 — Leitura e diagnóstico

1. Defina o resultado esperado de cada etapa: ambiente funcionando no primeiro dia, primeira alteração em produção na primeira ou segunda semana, autonomia em uma área ao fim de 30 a 90 dias. Defina quem acompanha a pessoa nova.
2. Teste a experiência atual passando como uma pessoa nova: clone o repositório, siga a documentação e registre cada falha, passo ausente, acesso pendente e termo sem explicação. O tempo até o primeiro teste verde é uma boa medida.
3. Levante o conhecimento que vive só na cabeça de uma pessoa: sistemas sem outro responsável, decisões sem registro, procedimentos manuais, senhas e acessos pessoais, e partes do código que só uma pessoa altera (risco de pessoa-chave).
4. Para uma saída ou troca de responsável, liste sistemas, acessos, integrações, rotinas operacionais, contatos e pendências, e quando a transição precisa estar concluída.

Em **modo somente leitura**, entregue os achados sobre o onboarding e sobre os riscos de conhecimento no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem alterar o projeto.

## Parte 2 — Implementação e validação

1. Prepare o ambiente com um comando ou lista curta, com dados de exemplo, e mantenha o guia de início testado e datado. Peça à pessoa nova que corrija o guia no primeiro dia: isso mantém a documentação viva.
2. Monte um mapa do sistema: visão geral da arquitetura, onde fica cada coisa, fluxos principais, glossário do domínio, como fazer deploy e como diagnosticar problemas. Registre decisões importantes em formato curto.
3. Ofereça um plano de 30, 60 e 90 dias com tarefas pequenas e reais, de risco baixo, que percorrem o fluxo completo (código, revisão, testes, deploy), um padrinho ou madrinha para dúvidas e reuniões individuais regulares.
4. Para transferência, faça sessões de explicação gravadas ou escritas com o ocupante atual, acompanhe a outra pessoa em tarefas reais (ela faz, a antiga observa) e só encerre quando um incidente simulado for resolvido pela nova responsável.
5. Reduza a dependência de pessoas-chave: documentação executável (scripts, testes, runbooks), revisão de código por mais de uma pessoa, rodízio de plantão e registro dos responsáveis conforme [service-catalog-and-ownership](../service-catalog-and-ownership/SKILL.md).
6. Colete retorno de quem entrou (o que faltou, o que sobrou) e meça o tempo até a primeira contribuição para melhorar o processo.

## Entrega

Entregue o guia de início testado, o mapa do sistema, o plano de 30, 60 e 90 dias, o inventário de conhecimento e de acessos de uma transição, o registro das lacunas corrigidas e o resultado medido (tempo até o primeiro teste verde e até a primeira contribuição).

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Quando a única pessoa que conhece o módulo de faturamento vai sair, mapeie o que só ela sabe, grave sessões sobre os fluxos críticos, faça a substituta executar um deploy e um incidente simulado com a orientação dela e registre os procedimentos em um runbook.

## Skills relacionadas

- [agent-project-onboarding](../agent-project-onboarding/SKILL.md) para agentes de IA que passam a trabalhar no projeto.
- [reproducible-development-environments](../reproducible-development-environments/SKILL.md) para o ambiente que a pessoa nova usa no primeiro dia.
- [service-catalog-and-ownership](../service-catalog-and-ownership/SKILL.md) para registrar quem é responsável por cada sistema.
- [engineering-hiring-and-interviews](../engineering-hiring-and-interviews/SKILL.md) para o processo de contratação que antecede a integração.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
