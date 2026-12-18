---
name: scientific-peer-review-and-rebuttal
description: "Use when drafting scientific peer reviews or point-by-point rebuttals and checking revised manuscripts against reviewer comments. Use para elaborar parecer científico, responder aos pareceristas e conferir correções do manuscrito antes da ressubmissão."
---

# Revisão científica por pares e resposta aos pareceristas

## Parte 1 — Análise e planejamento

1. Identifique o papel solicitado (parecerista ou autor), periódico, rodada e versão. Antes de processar conteúdo confidencial, confira regras de uso e declaração de IA, sigilo, anonimato e conflitos de interesse. Se o uso for proibido ou incerto, limite-se a orientações genéricas sem examinar o material.
2. Separe os documentos por destinatário. Não tente identificar participantes anônimos nem envie material a serviços externos. Registre limitações de competência e encaminhe potenciais conflitos ao editor por meio do responsável humano.
3. Como parecerista, compare a contribuição alegada com a literatura consultada. Confira desenho, amostragem, controles, dados ausentes, testes, pressupostos, estimativas e incerteza. Confronte conclusões com tabelas, figuras e limitações. Identifique o que não pôde verificar.
4. Como autor, preserve o manuscrito submetido, a decisão e os comentários recebidos. Divida pedidos compostos em itens com IDs estáveis por rodada e revisor. Separe exigências editoriais de sugestões e sinalize instruções conflitantes.
5. Classifique como maior o problema que afeta validade, interpretação ou conclusão e como menor o ajuste localizado de clareza ou apresentação. Justifique com localização e evidência. Diferencie ausência de relato de erro demonstrado.

Em **modo somente leitura**, preserve os originais e grave apenas relatórios. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. No fluxo do parecerista, redija síntese da contribuição, pontos fortes, limitações e comentários numerados com impacto e ação verificável. Reserve observações confidenciais e recomendações ao editor em arquivo separado. Não altere o manuscrito nem assuma a decisão editorial.
2. No fluxo do autor, responda ponto a ponto. Registre `ID | Pedido | Decisão | Justificativa | Alteração | Página/linha | Estado`. Explique concordância parcial ou discordância com evidências. Mantenha análises não realizadas como pendentes.
3. Como autor, aplique somente alterações autorizadas em cópia versionada. Nunca invente resultados, referências, justificativas ou aprovações. Confira mudanças em métodos, números, figuras, resumo e conclusão. Gere versão limpa e versão com alterações destacadas.
4. Como autor, compare as versões com o original. Verifique cada resposta contra a alteração efetiva e atualize páginas e linhas após a paginação final, indicando a versão citada. Detecte IDs duplicados, pedidos sem resposta e mudanças sem justificativa.
5. Confira anonimato em propriedades, comentários, histórico e anexos. Mantenha material confidencial do editor fora da entrega aos autores. Liste bloqueios antes da ressubmissão. Exija revisão humana e autorização explícita antes de enviar qualquer documento.

## Entrega

Entregue o parecer ou a carta de resposta com matriz e versões conforme o papel e o escopo. Em revisão ou auditoria completa, gere relatório técnico em `.md` e `.pdf` por destinatário seguindo project-review-router. Em instalação parcial, siga este fluxo e renderize o Markdown em PDF com resumo, evidências, severidade, ações e limites. Confira arquivos, sigilo e falhas de geração.

### Exemplo

Se um parecerista pedir uma análise de sensibilidade ainda não executada, registre o pedido como pendente. Só cite resultados após conferir a execução e sua localização no manuscrito.

## Skills relacionadas

- [scientific-article-and-jats-publishing](../scientific-article-and-jats-publishing/SKILL.md)
- [systematic-review-and-meta-analysis](../systematic-review-and-meta-analysis/SKILL.md)
- [editorial-governance-and-release-management](../editorial-governance-and-release-management/SKILL.md)
- [exploratory-data-analysis-and-statistics](../exploratory-data-analysis-and-statistics/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
