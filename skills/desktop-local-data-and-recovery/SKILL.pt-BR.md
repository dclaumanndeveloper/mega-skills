---
name: desktop-local-data-and-recovery
description: "Use when designing or repairing persistent data in installed desktop apps, including embedded SQLite, user documents, per-user settings, interrupted migrations, disk-full writes, and local restore. Use para projetar ou corrigir dados locais em apps desktop, incluindo SQLite embarcado, documentos, configurações, migrações interrompidas e restauração."
---

# Persistência e recuperação de dados locais em desktop

## Parte 1 — Leitura e avaliação

1. Inventarie documentos que são fonte de verdade, bancos embarcados, configurações e caches recriáveis. Registre caminhos, isolamento por usuário, permissões, versões de esquema, caminhos de atualização suportados e processos que gravam, incluindo tarefas em segundo plano e instâncias simultâneas.
2. Mapeie as etapas de salvamento, migração, backup e restauração. Identifique o que pode ser perdido em cada ponto de interrupção e como o usuário sabe que uma alteração foi salva. Defina a perda aceitável e o comportamento de versões antigas diante de formatos mais novos.
3. Em modo somente leitura, entregue achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Valide com cópias descartáveis e registre combinações de armazenamento ou sistema não testadas.

## Parte 2 — Implementação e verificação

1. Use os caminhos por usuário e as permissões previstos pelo framework ou sistema. Para salvar um documento, prepare um arquivo temporário no mesmo sistema de arquivos, confirme a gravação conforme a durabilidade exigida e use a substituição atômica da plataforma quando disponível. Confira cada resultado, preserve os dados anteriores se a substituição falhar e limpe o estado de alterações pendentes só após o sucesso. Informe falhas de espaço ou permissão e ofereça nova tentativa ou a opção de salvar em outro caminho.
2. Em bancos embarcados, agrupe escritas relacionadas em transações e use os mecanismos de bloqueio suportados. Impeça escritas de outras instâncias durante a mudança de esquema e releia a versão do esquema sob o bloqueio de migração. Confirme no mesmo commit as mudanças transacionais de esquema e o marcador de versão. Para etapas não transacionais, use uma cópia de preparação ou etapas retomáveis com progresso persistido e recuperação verificada. Recuse formatos mais novos incompatíveis sem gravar neles.
3. Faça um backup consistente antes da migração com o mecanismo de snapshot do motor. Para um SQLite ativo, use a API de backup online ou um snapshot consistente equivalente, incluindo dados confirmados no WAL. Valide a restauração em outro caminho com verificações de integridade e leituras pelo app antes de substituir dados. Preserve o armazenamento com falha para diagnóstico e considere as edições feitas desde o snapshot antes de uma restauração autorizada.
4. Nos builds instaláveis suportados, simule encerramento antes e depois do commit ou da substituição, disco cheio, acesso concorrente e backup corrompido ou incompatível. Reabra pelo app e confira esquema, registros representativos e disponibilidade de edições pendentes quando aplicável. Verifique que novas tentativas não duplicam mudanças e que a recuperação nunca inicializa silenciosamente um armazenamento vazio sobre o existente.

## Entregáveis

Entregue inventário, regras de compatibilidade, proteções implementadas e evidências de cada falha e recuperação. Use [Distribuição de aplicativos desktop](../desktop-release-and-distribution/SKILL.md) para promover versões e [Backup e recuperação](../backup-and-recovery/SKILL.md) para a validação mais ampla de backups. Em uma instalação parcial, aplique verificações mínimas equivalentes e registre as pendências.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Crie um snapshot verificado de um banco SQLite em modo WAL com registros confirmados. Encerre o app de teste durante a migração e reabra com o mesmo perfil. Verifique se o esquema anterior e os dados seguem consistentes ou se o app detecta a migração já confirmada e evita repeti-la. Restaure o snapshot em um perfil separado e confirme que o app abre os registros esperados.
