---
name: analytics-data-access-governance
description: "Use when analytical datasets need consistent row, column, or aggregate access across SQL, dashboards, exports, and scheduled reports. Use ao governar o acesso a dados analíticos."
---

# Controle de acesso a dados analíticos

## Parte 1 — Leitura e diagnóstico

1. Inventarie conjuntos de dados, proprietários, classificações e caminhos de consumo. Inclua SQL direto, visões, painéis, APIs, caches, extrações e entregas agendadas. Identifique a identidade usada para consultar e a identidade do destinatário quando forem distintas.
2. Defina a matriz de acesso com perfis, regiões ou organizações, colunas sensíveis, recortes agregados e operações autorizadas. Registre como conceder, revisar e revogar acesso. Quando o público só puder ver agregados, avalie a exposição por grupos pequenos, filtros, detalhamento e combinações de consultas.
3. Determine onde a política é aplicada e como será mantida através de derivados. Mapeie credenciais compartilhadas, cópias e artefatos exportados. Defina quais acessos a artefatos ainda podem ser revogados após a geração e como lidar com cópias já entregues. Em modo somente leitura, entregue o mapa, os achados e a matriz de teste.

## Parte 2 — Implementação e validação

1. Reutilize as políticas de autorização e os recursos do banco ou da plataforma analítica. Aplique filtros por linha, restrição ou mascaramento de coluna e controles de agregação na fronteira confiável de consulta. Restrinja o acesso direto às tabelas base, às materializações e aos objetos de exportação. Quando a ferramenta usar uma conta de serviço, preserve ou verifique o escopo do consumidor efetivo.
2. Vincule caches e artefatos ao escopo autorizado e invalide ou revalide resultados quando as permissões mudarem. Para exportações e relatórios agendados, verifique acesso na execução e na entrega, inclusive quando a tarefa já estiver na fila. Proteja links e arquivos armazenados conforme a política. Após revogação, verifique que novas consultas, reenvios e downloads gerenciados são bloqueados.
3. Teste com identidades sintéticas. Compare consultas, painéis, detalhamento, exportações e agendamentos sob perfis distintos. Inclua uma revogação após enfileirar uma exportação, um cache gerado antes da mudança e uma conta de serviço com acesso mais amplo que o destinatário. Confira que o mascaramento se mantém em derivados e que agregações não revelam campos ou grupos protegidos.
4. Registre concessões, alterações, consultas e exportações conforme a política, minimizando dados sensíveis nos logs. Use `authorization-and-tenant-isolation` para a política central de identidade e `analytics-semantic-layer` para definições reutilizáveis de métricas.

Entregue a matriz de acesso, os pontos de aplicação, o procedimento de revogação e as evidências dos testes por caminho de consumo.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se um dashboard mostra a todos os analistas dados que a consulta SQL restringe, aplique a mesma regra de linha e coluna nas duas camadas e teste com perfis diferentes que as exportações respeitam o mesmo limite.

## Skills relacionadas

- [differential-privacy-for-analytics](../differential-privacy-for-analytics/SKILL.md) para proteger resultados agregados com privacidade diferencial.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
