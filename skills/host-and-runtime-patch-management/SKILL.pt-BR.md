---
name: host-and-runtime-patch-management
description: "Use when planning or executing operating system, runtime, and base image patching, including inventory, end-of-life tracking, maintenance windows, and rollback. Use para planejar e executar a atualização de sistema operacional, runtimes e imagens base: inventário, fim de suporte, janelas de manutenção e reversão."
---

# Gestão de atualizações de hosts e runtimes

Esta skill trata da camada de **sistema operacional, runtimes e imagens base**. Dependências de código ficam em `../dependency-update-automation/SKILL.md` e correções de achados de revisão em `../cybersecurity-remediation/SKILL.md`.

## Parte 1 — Leitura e diagnóstico

1. Monte o inventário: hosts, VMs, nós de contêiner, imagens base, runtimes (Node, Python, Java, .NET, Go), bancos e agentes instalados, com versão atual, responsável, ambiente e criticidade. Identifique ativos sem dono, sem gerenciamento ou fora do inventário.
2. Classifique cada item pelo estado de suporte: versão mantida, fim de suporte próximo ou já encerrado. Registre a data de fim de suporte do fornecedor e o que impede a atualização, como dependência de versão ou software legado.
3. Priorize as atualizações pela exposição e pelo risco: serviços na internet, vulnerabilidades com exploração conhecida ou alta probabilidade, ativos com dados sensíveis e componentes sem suporte. Verifique a defasagem em relação ao prazo definido pela política do projeto e registre exceções com motivo, responsável e prazo.

Em **modo somente leitura**, entregue o inventário, a matriz `ativo | versão | suporte | exposição | prioridade | bloqueio` e registre os achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Defina a política: prazos por prioridade, janelas de manutenção, ambientes de teste prévio e critérios de aprovação. Prefira reconstruir imagens e substituir instâncias a modificar hosts em execução, e versione a configuração conforme `../infrastructure-as-code/SKILL.md`.
2. Atualize em etapas: homologação, um subconjunto pequeno de produção, depois o restante, com verificação de saúde entre as etapas e pausa automática diante de desvio. Em serviços com réplicas, atualize uma de cada vez e preserve a capacidade. Planeje reinicializações e a ordem de dependências, como banco antes de aplicação quando exigido.
3. Antes de atualizar, confirme backup ou ponto de recuperação conforme `../backup-and-recovery/SKILL.md` e defina a reversão: imagem anterior mantida, pacote fixado e critério de retorno. Para atualização de versão principal de runtime ou banco, rode os testes de compatibilidade e use `../zero-downtime-schema-migrations/SKILL.md` se houver mudança de esquema.
4. Automatize a detecção de versões defasadas e de fim de suporte, com alerta ao responsável. Para contêineres, reconstrua imagens base em agenda e quando houver correção relevante, e valide o resultado com `../container-runtime-hardening/SKILL.md`.
5. Valide em ambiente isolado antes de produção: inicialização, saúde, fluxos críticos, desempenho e logs de erro. Confirme que a versão efetiva mudou em todos os alvos, que não restaram nós antigos e que a reversão funciona em um teste.

## Entrega

Entregue o inventário, a política, o plano por etapas com janelas, as evidências de validação e o plano de reversão. Marque ativos sem dono, exceções vencidas e itens ainda não atualizados. Aplicar mudanças em produção exige autorização e janela aprovada.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Em uma imagem base de runtime com fim de suporte em dois meses, reconstrua a imagem na versão mantida, rode os testes em homologação, implante em uma réplica em produção, confirme a saúde e só então atualize as demais, mantendo a imagem anterior para reversão.

## Skills relacionadas

- [linux-server-hardening-and-administration](../linux-server-hardening-and-administration/SKILL.md) para a configuração segura do host além das atualizações.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
