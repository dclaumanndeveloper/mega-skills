---
name: technical-seo-and-indexing
description: "Use when auditing technical SEO, implementing indexation controls, or validating site migrations. Use ao auditar rastreamento e indexação ou implementar SEO técnico em sites novos e existentes."
---

# SEO técnico e indexação de sites

Para revisar a atualidade de um acervo e priorizar atualizações em lote, use [content-freshness-and-decay-audit](../content-freshness-and-decay-audit/SKILL.md).

Para transferir um acervo editorial entre CMS e validar o resultado, use [cms-content-migration-and-validation](../cms-content-migration-and-validation/SKILL.md).

## Parte 1 — Leitura e planejamento

1. Leia a configuração de rotas, renderização, metadados e deploy. Em sites existentes, inventarie templates e amostre URLs públicas, privadas, multilingues, paginadas e com filtros. Em projetos novos, faça o inventário a partir das rotas previstas.
2. Para cada grupo, defina a URL canônica, a intenção de indexação e a origem dos metadados. Confira respostas HTTP, redirecionamentos, links internos, robots.txt, sitemaps, meta robots, X-Robots-Tag e HTML inicial e renderizado.
3. Se houver acesso a dados do Search Console, confronte a intenção de indexação com o estado observado pelo buscador. Registre a URL, a evidência, o impacto e a correção proposta. Em migrações, prepare o mapa de URLs antigas e destinos equivalentes.
4. Entregue o relatório priorizado e os critérios de aceite por template. Em pedidos de auditoria, encerre após o relatório.

## Parte 2 — Implementação e testes

1. Reutilize os recursos da stack para aplicar metadados, URLs canônicas absolutas e dados estruturados coerentes com o conteúdo visível. Quando houver páginas localizadas equivalentes, valide os destinos e vínculos recíprocos de hreflang.
2. Gere sitemaps com URLs públicas, canônicas e indexáveis que respondam com sucesso. Configure robots.txt para orientar rastreamento e use noindex nas páginas públicas que devem ficar fora do índice, mantendo a diretiva acessível ao rastreador. Proteja páginas privadas e ambientes restritos com autenticação.
3. Aplique redirecionamentos permanentes para destinos equivalentes em migrações definitivas. Atualize links internos e sitemaps. Retorne 404 ou 410 conforme a política do site quando o conteúdo removido não tiver substituto.
4. Valide em ambiente de teste URLs representativas de cada template, incluindo status HTTP, canônicas, diretivas, HTML renderizado, dados estruturados e ausência de ciclos ou cadeias de redirecionamento. Inclua verificações de regressão para as páginas críticas.
5. Entregue as alterações, as evidências e as pendências. Após um deploy autorizado, valide os sinais publicados e registre quais estados de indexação ainda dependem de novo rastreamento pelo buscador.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Antes de migrar um site, mapeie as URLs antigas e novas, configure redirecionamentos permanentes, confira robots, sitemap e canônicas e acompanhe a indexação depois da virada.

## Skills relacionadas

- [frontend-performance-optimization](../frontend-performance-optimization/SKILL.md) para desempenho e Core Web Vitals.
- [internationalization-and-localization](../internationalization-and-localization/SKILL.md) para estratégia de idiomas e localidades.
- [editorial-content-production](../editorial-content-production/SKILL.md) para a produção do conteúdo que será indexado.
- [conversion-optimization-and-landing-pages](../conversion-optimization-and-landing-pages/SKILL.md) para converter o tráfego que chega pelos buscadores.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
