---
name: content-syndication-and-feed-management
description: "Use when auditing or generating editorial RSS 2.0, Atom and JSON Feed endpoints, integrating CMS updates, HTTP caching and WebSub notifications. Use para auditar, gerar e monitorar feeds editoriais RSS, Atom e JSON Feed, distribuir conteúdo por WebSub e evitar duplicações."
---

# Distribuição de conteúdo e gestão de feeds editoriais

## Parte 1 — Análise e planejamento

1. Inventarie fontes, CMS, rotas, formatos, consumidores e histórico de identificadores. Registre por feed `URL | idioma | categoria | autor | elegibilidade | tamanho da janela | frequência | responsável`. Verifique se os filtros combinados correspondem ao público previsto.
2. Confirme licenças de republicação, créditos e uso de mídias. Defina resumo ou texto integral por canal. Exclua rascunhos, conteúdo privado, agendamentos futuros, campos internos e URLs com credenciais. Não distribua conteúdo restrito por um feed público.
3. Compare os feeds existentes com a origem publicada. Verifique descoberta no HTML, cabeçalhos HTTP, IDs duplicados, datas, ordenação, links, anexos e atualização do item mais recente. Registre falhas por URL e ID com evidências sem segredos.
4. Planeje identidade estável por origem, item e variante editorial. Preserve IDs anteriores em migrações. Defina como tratar edições, remoções, mudanças de categoria e falhas de sincronização. Combine metas de disponibilidade e atraso entre publicação e distribuição.

Em **modo somente leitura**, grave apenas relatórios. Não altere o CMS, caches, assinaturas ou hubs. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. No WordPress, avalie feeds nativos, filtros e API REST. Em CMS headless, use a API de conteúdo publicado com paginação e eventos autenticados. Normalize IDs, URLs absolutas, títulos, idiomas, autoria, datas e mídias. Sanitize HTML e serialize XML e JSON com bibliotecas adequadas.
2. Gere os formatos solicitados. No [RSS 2.0](https://www.rssboard.org/rss-specification), mantenha `guid` estável e use `isPermaLink="false"` para IDs opacos. No [Atom](https://www.rfc-editor.org/rfc/rfc4287), use IDs permanentes em formato IRI e `updated`. No [JSON Feed 1.1](https://www.jsonfeed.org/version/1.1/), use ID textual e `content_text` ou `content_html`. Respeite datas e tipos MIME de cada formato.
3. Processe incrementos por revisão, ignore eventos duplicados e confira o estado atual na origem antes de aplicar eventos atrasados. Recalcule as janelas dos feeds antigos e novos, com desempate por ID. Valide antes da troca atômica. Reconcilie periodicamente com a fonte e invalide cópias em cache de itens retirados.
4. Publique links de descoberta `rel="alternate"` no HTML. Configure Cache-Control, ETag por representação e Last-Modified pela alteração efetiva do feed. Em GET condicional, priorize If-None-Match sobre If-Modified-Since. Teste 304 sem corpo quando o validador coincidir e 200 com a nova versão após alterações.
5. Para [WebSub](https://www.w3.org/TR/websub/), anuncie `rel="hub"` e `rel="self"` nos cabeçalhos Link. Notifique o hub pelo método suportado somente após confirmar a versão disponível. Teste assinatura, entrega e renovação em ambiente isolado. Limite retentativas e mantenha consulta periódica como alternativa.
6. Valide sintaxe, campos obrigatórios e leitura em agregadores compatíveis. Teste acentos, links, mídias, edição sem duplicação, remoção e indisponibilidade do hub. Monitore respostas HTTP, falhas de leitura, divergências e atraso em relação à origem. Não confunda ausência de novas publicações com falha de atualização.

## Entrega

Entregue configurações, endpoints, resultados por formato, monitoramento e instruções de reversão. Não restaure conteúdo revogado nem prometa apagar cópias já recebidas. Exija autorização para publicação e notificações externas.
Em revisão ou auditoria completa, gere relatório técnico em `.md` e `.pdf` conforme project-review-router. Em instalação parcial, renderize o Markdown em PDF com resumo, severidades, evidências, ações e limites. Confira ambos os arquivos.

### Exemplo

Ao mudar uma notícia de categoria, confira sua saída do feed antigo, entrada no novo e permanência com o mesmo ID no feed geral.

## Skills relacionadas

- [editorial-content-production](../editorial-content-production/SKILL.md)
- [podcast-production-and-distribution](../podcast-production-and-distribution/SKILL.md)
- [technical-seo-and-indexing](../technical-seo-and-indexing/SKILL.md)
- [cms-content-migration-and-validation](../cms-content-migration-and-validation/SKILL.md)
- [media-asset-and-rights-management](../media-asset-and-rights-management/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
