---
name: database-migration
description: Use when moving existing data between database instances or engines, rehearsing a migration, validating copied data, or performing an authorized cutover. Use também para migrar dados entre instâncias ou motores de banco, ensaiar carga, validar paridade e conduzir virada autorizada.
---

# Migração de dados entre bancos

Planeje, ensaie e verifique a transferência de dados. Preserve a origem e trate a mudança de tráfego como uma etapa com critérios próprios de aceitação.

## 1. Definir escopo e estratégia

- Identifique origem e destino, motores e versões, volume, taxa de escrita, dependências, janela de indisponibilidade e perda de dados tolerada. Confirme ambiente e autorização para cada conexão. Proteja credenciais, dumps, logs e dados pessoais.
- Inventarie tabelas ou coleções, chaves, dependências, objetos de banco, permissões, jobs e consumidores. Registre o que precisa ser convertido, recriado ou validado na aplicação.
- No mesmo motor, avalie ferramentas nativas, backup e restore ou replicação. Confirme compatibilidade de versões, extensões, collation e caminhos de upgrade suportados.
- Entre motores diferentes, mapeie tipos, precisão, nulos, timestamps, Unicode, collation, IDs, restrições e semântica de consultas. Para modelos de dados diferentes, defina a transformação e os invariantes do domínio. Teste valores de fronteira e registre conversões com perda ou rejeições.
- Escolha uma cópia com pausa de escrita ou uma carga inicial consistente seguida de captura de alterações. Para sincronização incremental, confirme suporte a inserções, atualizações, exclusões e evolução de schema. Vincule o snapshot a um checkpoint e preserve os logs necessários até a conclusão.

## 2. Ensaiar e validar

- Configure o destino isolado e execute o pipeline com dados representativos. Meça duração, espaço, impacto na origem e atraso. Torne lotes retomáveis e reaplicáveis sem duplicar efeitos. Registre checkpoints e reconcilie registros rejeitados antes de prosseguir.
- Compare origem e destino no mesmo ponto lógico. Confira contagens por partição ou tabela, somas ou hashes normalizados quando comparáveis, chaves, referências e amostras representativas. Entre motores diferentes, compare valores após as transformações esperadas. Valide consultas, permissões e fluxos da aplicação no destino.
- Teste a recuperação e o retorno antes da migração real. Use [backup-and-recovery](../backup-and-recovery/SKILL.md) para validar cópias recuperáveis e [orm-schema-validation](../orm-schema-validation/SKILL.md) quando o projeto usar ORM.

## 3. Transferir tráfego e escritas

- Confirme autorização para o ambiente e a janela. Registre o último ponto consistente e as condições para avançar ou abortar. Pause ou drene escritas e jobs quando a estratégia exigir. Valide o checkpoint final e reconcilie a diferença antes de liberar o destino.
- Garanta uma única origem de escrita durante a troca, salvo quando houver um protocolo de coexistência testado. Redirecione os consumidores conforme a ordem planejada. Verifique integridade, erros, latência e tarefas dependentes após a troca.
- Se o destino já recebeu escritas, preserve e reconcilie essas alterações antes de voltar a origem ao serviço. Quando a sincronização reversa estiver indisponível, defina previamente como recuperar ou continuar no destino. Mantenha a origem e os backups pelo período acordado.

## 4. Entregar

Inclua mapeamento, comandos ou configuração, resultados do ensaio, evidências de paridade, divergências aceitas, checkpoints, tempo medido e plano de troca e recuperação. Informe quais etapas foram ensaiadas ou executadas e o estado de cada ambiente. Em instalações parciais, se alguma skill irmã referenciada não estiver instalada localmente, aplique a verificação mínima equivalente e registre o que ficou fora de escopo ou pendente em vez de falhar.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para mover MySQL para PostgreSQL, teste a conversão de timestamps e tipos numéricos antes da carga completa. Valide a cópia e aplique as alterações acumuladas. Antes de redirecionar as escritas, confirme a paridade no checkpoint final e o procedimento para reconciliar dados que chegarem após a troca.

## Skills relacionadas

- [database-maintenance-and-version-upgrades](../database-maintenance-and-version-upgrades/SKILL.md) para upgrades de versão no mesmo servidor e manutenção rotineira.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
