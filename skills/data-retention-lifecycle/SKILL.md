---
name: data-retention-lifecycle
description: Use when auditing data retention, proposing lifecycle policies, or implementing approved archival, anonymization, and deletion routines.
---

# Retenção e ciclo de vida de dados

Audite a retenção atual ou implemente políticas aprovadas. Confirme com os responsáveis os prazos, as exceções e o tratamento ao vencer cada prazo.

## 1. Auditar e propor

- Identifique categorias de dados, finalidade, responsável, ambiente, consumidores e cópias. Use [data-lineage-catalog](../data-lineage-catalog/SKILL.md) para mapear réplicas, caches, índices, exportações, backups e fornecedores. Registre fontes e lacunas sem copiar valores sensíveis.
- Compare políticas declaradas com configurações, rotinas e métricas disponíveis. Para cada categoria, proponha prazo ou condição de término, evento inicial, fuso, destino após vencimento e responsável. Registre a origem dos requisitos legais, contratuais e operacionais. Encaminhe requisitos conflitantes ou desconhecidos ao responsável pela política.
- Inclua obrigações de preservação, com escopo e condição de liberação. Suspenda ações irreversíveis quando houver obrigação ativa ou o estado da preservação estiver indisponível. Diferencie anonimização verificável de pseudonimização.

## 2. Implementar e simular

- Versione regras e rotinas. Escolha mecanismo nativo ou executor persistente conforme o projeto. Use permissões mínimas e mantenha a rotina destrutiva desativada até a aprovação.
- Faça uma simulação em leitura com a regra exata. Informe data de corte, contagens por categoria, exclusões por preservação, dependências, cascatas e efeito estimado. Ensaie em ambiente isolado com dados sintéticos, incluindo vencimento no limite, preservação ativa, falha parcial, retry e chegada de novos dados.
- Confirme aprovação explícita para exclusão ou anonimização irreversível. Vincule a aprovação à versão da regra, ao ambiente, ao recorte e ao limite de impacto. Uma aprovação pode cobrir execuções recorrentes dentro desses limites. Mudanças de escopo exigem nova aprovação.
- Antes de cada lote, revalide o alvo e a elegibilidade, incluindo preservações adicionadas após a simulação. Use lotes limitados, retomada idempotente, logs sanitizados e interrupção diante de desvio. Verifique que registros elegíveis foram tratados e que registros protegidos foram preservados.

## 3. Tratar cópias e verificar

- Confirme o efeito em réplicas, caches, índices e exportações. Para cópias que expiram pela política do provedor, registre a janela residual e as restrições de acesso. Evite reintroduzir dados excluídos ao restaurar backups. Teste o processo em isolamento com [backup-and-recovery](../backup-and-recovery/SKILL.md).
- Entregue a matriz de políticas, os achados priorizados, o resultado da simulação, as aprovações e as evidências por destino. Para rotinas recorrentes, informe frequência, alertas e última execução confirmada. Indique o que ficou preparado, aguardando aprovação ou pendente de verificação.

### Exemplo

Para logs com prazo aprovado, simule a seleção pelo timestamp definido e exclua da seleção os registros cobertos por preservação. Confirme a regra e a contagem com o responsável antes de ativar a rotina. Verifique a expiração nas cópias e teste a restauração de um backup em ambiente isolado.
