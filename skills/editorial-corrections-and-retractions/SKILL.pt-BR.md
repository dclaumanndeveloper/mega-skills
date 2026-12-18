---
name: editorial-corrections-and-retractions
description: "Use when coordinating post-publication corrections, errata and retractions across channels, tracking syndicated copies and verifying public notices. Use para coordenar erratas e retratações editoriais após publicação, rastrear republicações e verificar correções multicanal."
---

# Gestão de erratas e retratações editoriais

Use para acompanhar um erro desde a publicação original até a última cópia conhecida. Para uma única edição impressa, siga o fluxo da publicação.

Para preservar versões navegáveis de publicações web antes ou depois de mudanças, use [web-content-archiving-and-preservation](../web-content-archiving-and-preservation/SKILL.md).

## Parte 1 — Análise e planejamento

1. Abra um caso com identificador, responsável, data, URL original e alegação contestada. Compare a versão publicada com fontes primárias datadas. Separe erro confirmado, contestação pendente e fato posterior. Encaminhe dúvidas ao editor.
2. Mapeie original, traduções, recortes, newsletters, feeds e republicações por ID, URL, versão, responsável e possibilidade de edição. Diferencie canais próprios de parceiros e registre limites de cobertura.
3. Classifique a gravidade pelo dano potencial, alcance, urgência e efeito na conclusão. Priorize riscos à segurança ou privacidade. Solicite avaliação jurídica quando necessário.
4. Proponha atualização para fato posterior, errata para erro localizado e retratação quando a conclusão perder sustentação. Justifique remoção separadamente por risco ou obrigação. Defina aprovadores e prazo por canal.

Em **modo somente leitura**, grave apenas relatórios. Não altere publicações, limpe caches ou contate parceiros. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Preserve em acesso restrito a versão anterior e as decisões conforme as regras de retenção e privacidade. Redija nota datada com o que mudou, motivo, evidência e impacto na conclusão. Evite repetir dados sensíveis.
2. Prepare alterações em cópias privadas. Vincule a nota à publicação e vice-versa quando seguro. Sinalize retratações no início do conteúdo. Para remoção, mantenha aviso no endereço original se permitido.
3. Exija autorização explícita do usuário por ação, versão e destino. Antes de aplicar, confira a revisão atual e interrompa o destino se houver edição concorrente. Registre cada ação por caso, canal e revisão para evitar duplicatas.
4. Atualize texto, títulos, metadados, prévias e feeds preservando identificadores estáveis. Invalide caches afetados. Para mensagens imutáveis, prepare uma correção separada. Solicite retificação a parceiros apenas com autorização.
5. Confira a página pública sem sessão, o item no feed e cada cópia acessível. Compare com a versão aprovada e teste os links. Separe casos verificados, pendentes de terceiros, inacessíveis e com falha. Um pedido enviado não confirma a correção.
6. Simule em ambiente isolado cache antigo, reexecução, edição concorrente e falha parcial. Reconcilie respostas incertas antes de repetir. Em falha, encaminhe pendências com prazo e responsável sem restaurar automaticamente o erro.

## Entrega

Entregue decisão fundamentada, nota, mapa de cópias, histórico e evidências por destino. Em revisão ou auditoria completa, gere relatório técnico em `.md` e `.pdf` seguindo project-review-router. Em instalação parcial, siga este fluxo e renderize o Markdown em PDF com resumo, evidências, severidade, ações e limites. Confira os arquivos e informe falhas de geração.

### Exemplo

Uma taxa de 2% saiu como 20%. Se a conclusão continuar válida, prepare errata. Registre o portal corrigido e a cópia do parceiro pendente até verificar a mudança.

## Skills relacionadas

- [editorial-governance-and-release-management](../editorial-governance-and-release-management/SKILL.md)
- [magazine-and-newspaper-production](../magazine-and-newspaper-production/SKILL.md)
- [script-fact-checking-and-source-verification](../script-fact-checking-and-source-verification/SKILL.md)
- [content-syndication-and-feed-management](../content-syndication-and-feed-management/SKILL.md)
- [crisis-communication-and-reputation-management](../crisis-communication-and-reputation-management/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
