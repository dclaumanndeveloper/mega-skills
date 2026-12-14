---
name: data-loss-prevention
description: "Use when preventing sensitive data leakage through exports, downloads, or outbound sharing with content-based policies. Use para prevenir vazamento de dados em exportações, downloads e compartilhamentos conforme o conteúdo e o destino."
---

# Prevenção de vazamento de dados em exportações e compartilhamentos

## Parte 1 — Leitura e diagnóstico

1. Inventarie classes de dados, responsáveis, destinos autorizados e canais de saída. Inclua downloads, relatórios agendados, anexos, links e integrações. Mapeie onde o conteúdo é gerado, armazenado temporariamente e entregue.
2. Defina com os responsáveis a matriz `classe | canal | destinatário | finalidade | decisão`. Especifique quando permitir, mascarar, alertar ou bloquear. Registre a precedência de regras, o tratamento de dados não classificados e os limites de exceções autorizadas.
3. Identifique formatos que podem ser inspecionados, limites de tamanho e pontos em que a classificação pode ficar indisponível. Defina o comportamento quando o resultado for incerto e os critérios aceitáveis de cobertura, latência e falsos positivos.

Em **modo somente leitura**, entregue a matriz e o plano de teste. Registre achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Aplique a política antes de entregar o artefato ou emitir o link. Para jobs assíncronos, preserve a identidade, o escopo e o destino da solicitação original. Revalide a política e a autorização antes da publicação e no acesso quando o canal suportar esse controle.
2. Mantenha artefatos temporários e saídas parciais em armazenamento restrito até a decisão. Inspecione a versão exata a ser liberada, valide a saída mascarada e bloqueie dados restritos quando a verificação obrigatória falhar. Defina expiração, revogação e limpeza compatíveis com o canal.
3. Versione regras e exceções com responsável, escopo, motivo e validade. Registre classe, canal, decisão e versão da política sem gravar valores sensíveis em logs, notificações ou filas de falhas.
4. Teste com dados inteiramente sintéticos. Cubra conteúdo interno, sensível e benigno semelhante, destinos permitidos e negados, mascaramento, arquivos grandes ou múltiplos e formatos não suportados. Simule falha do classificador, geração parcial, repetição do job e revogação enquanto a exportação está na fila. Confirme que somente a saída aprovada chega ao destino de teste.
5. Meça cobertura, falsos positivos e negativos e latência em exemplos rotulados. Ensaie em homologação e use observação sem relaxar controles existentes quando precisar ajustar regras. Ative em etapas e valide que a reversão mantém restritos os artefatos pendentes.

## Entrega

Entregue políticas versionadas, pontos de aplicação, evidências dos testes e procedimentos para exceções, expiração e reversão. Informe canais ou formatos com cobertura pendente.

Consulte `../analytics-data-access-governance/SKILL.md` para autorização analítica e `../bulk-data-import-and-export/SKILL.md` para processamento de arquivos. ## Skills relacionadas

- [privacy-impact-assessment-and-privacy-by-design](../privacy-impact-assessment-and-privacy-by-design/SKILL.md) para a avaliação de impacto à privacidade de novos usos de dados.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para exportações de relatórios, classifique colunas com CPF e e-mail como restritas, permita exportar completo só para o perfil financeiro, mascare para os demais, bloqueie envio a destinatários externos e meça falsos positivos por duas semanas em modo de alerta antes de bloquear.

Em instalação parcial, use os fluxos equivalentes do projeto.
