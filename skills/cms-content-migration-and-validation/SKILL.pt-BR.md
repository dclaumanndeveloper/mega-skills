---
name: cms-content-migration-and-validation
description: "Use when migrating editorial archives between CMS platforms, converting content models, preserving media and URLs or validating incremental imports. Use para migrar conteúdo entre CMS como WordPress, Strapi, Drupal, Ghost e Contentful, converter blocos, reconciliar acervos e retomar lotes sem duplicar registros."
---

# Migração e validação de conteúdo entre CMS

Para preservar versões navegáveis de publicações web antes ou depois de mudanças, use [web-content-archiving-and-preservation](../web-content-archiving-and-preservation/SKILL.md).

## Parte 1 — Análise e planejamento

1. Detecte origem, destino e versões pelos manifestos, configurações sem segredos, exportações e APIs autorizadas. Confirme as capacidades de leitura, escrita, paginação, rascunhos, idiomas e revisões. Registre limitações dos conectores antes de propor a transferência.
2. Inventarie por site, tipo, idioma e estado páginas, artigos, documentos, mídias, autores, categorias, tags e campos personalizados. Mapeie dependências, traduções, hierarquias, conteúdo incorporado, licenças, permissões, agendamentos e fusos.
3. Defina `tipo e campo de origem | destino | transformação | validação | perda prevista`. Identifique colisões de URLs, blocos incompatíveis e relações circulares. Vincule autores a identidades aprovadas sem copiar credenciais ou ampliar privilégios.
4. Planeje uma cópia inicial e incrementos por revisão ou cursor estável. Defina corte editorial, tratamento de exclusões, cópias de segurança, critérios de aceite e reversão. Se a origem não registrar exclusões, compare inventários completos e encaminhe ausências para revisão.
5. Simule a conversão sem gravar nos CMS. Apresente contagens e diferenças em amostra com rascunhos, conteúdo privado, traduções e páginas complexas. Bloqueie itens que perderiam restrições de acesso ou dados essenciais.

Em **modo somente leitura**, grave apenas relatórios. Não modifique conteúdo, rotas ou agendamentos. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

No WordPress, avalie WXR ou REST e confirme a disponibilidade dos arquivos de mídia. No Drupal, use JSON:API para entidades expostas. No Strapi, confira permissões e expansão de relações na API. No Ghost, valide os formatos de importação e exportação JSON. No Contentful, mapeie ambientes, modelos e idiomas pela Content Management API. Se faltar uma chave única ou mecanismo de idempotência, suspenda gravações de resultado incerto para reconciliação manual.

1. Implemente adaptadores conforme a versão, usando interfaces suportadas. Comece em homologação restrita, com notificações, publicação agendada e webhooks externos isolados. Registre por lote a chave estável de origem (site, tipo, ID e idioma), revisão, hash, ID de destino, estado e versão anterior.
2. Migre taxonomias e mídias permitidas. Confira tipo, integridade, créditos, legendas e textos alternativos por uso. Verifique a proteção dos arquivos pelas URLs diretas. Crie registros não públicos, depois resolva referências e ciclos pelo mapa de IDs.
3. Converta HTML, Markdown e blocos estruturados com analisadores próprios. Preserve títulos, listas, tabelas, âncoras e metadados SEO. Filtre conteúdo ativo não confiável e registre blocos sem equivalente. Reescreva links internos pelo mapa. Preserve URLs possíveis e prepare 301 apenas para mudanças permanentes com destino equivalente.
4. Processe lotes com limites de requisição e tentativas controladas. Após gravação incerta, consulte a chave de origem antes de repetir. Confirme a leitura no destino antes de marcar sucesso. Persista falhas para retomada e avance o cursor somente com todos os itens contabilizados. Separe conflitos de edição concorrente.
5. Automatize a comparação por chave, contagens, campos normalizados e relações. Teste páginas renderizadas, links, âncoras, URLs canônicas, cadeias e ciclos de redirecionamento, teclado e leitor de tela. Compare acesso anônimo e autenticado. Simule interrupção e reexecução sem duplicatas.
6. Ensaie a restauração em ambiente isolado. Antes da virada autorizada, estabilize as edições, aplique o último incremento e reconcilie novamente. Só ative rotas, visibilidade e agendamentos aprovados após o aceite. Monitore falhas e reverta pelo histórico do lote preservando edições posteriores. Não apague a origem.

## Entrega

Entregue adaptadores, mapa de campos, IDs e URLs, resultados por lote, perdas, pendências e instruções de retomada e reversão conforme o escopo. Diferencie simulação e execução real.
Em revisão ou auditoria completa, gere relatório técnico em `.md` e `.pdf` conforme project-review-router. Em instalação parcial, renderize o Markdown em PDF com resumo, severidades, evidências, ações e limites. Confira ambos os arquivos.

### Exemplo

Se a criação de uma página expirar sem resposta, procure a chave de origem no destino. Se houver uma única página correspondente, valide a revisão e recupere o ID antes de resolver os links.

## Skills relacionadas

- [content-freshness-and-decay-audit](../content-freshness-and-decay-audit/SKILL.md)
- [technical-seo-and-indexing](../technical-seo-and-indexing/SKILL.md)
- [media-asset-and-rights-management](../media-asset-and-rights-management/SKILL.md)
- [bulk-data-import-and-export](../bulk-data-import-and-export/SKILL.md)
- [differential-testing-and-migration-validation](../differential-testing-and-migration-validation/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
