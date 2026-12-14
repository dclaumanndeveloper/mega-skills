---
name: web-scraping-and-data-collection
description: "Use when collecting data from websites or public APIs by scraping or crawling: legal and ethical limits, robots.txt, rate limits, parsing, resilience, storage, and data quality. Use para coletar dados de sites ou APIs públicas por scraping ou crawling: limites legais e éticos, robots.txt, limite de taxa, parsing, resiliência, armazenamento e qualidade dos dados."
---

# Web scraping e coleta de dados

Esta skill trata de **coletar dados de fontes externas na web**. Importação de arquivos fica em `../bulk-data-import-and-export/SKILL.md`, extração de documentos em `../document-extraction-and-validation/SKILL.md`, qualidade em `../data-quality-validation/SKILL.md`, limites de taxa do próprio serviço em `../rate-limiting-and-backpressure/SKILL.md`, SEO do seu site em `../technical-seo-and-indexing/SKILL.md` e execução isolada em `../untrusted-code-execution-sandboxing/SKILL.md`. Esta skill não é aconselhamento jurídico.

## Parte 1 — Leitura e diagnóstico

1. Defina o objetivo, quais dados são necessários e se existe uma forma melhor que o scraping: API oficial, exportação, feed, parceria ou dados abertos. Prefira sempre a fonte oficial.
2. Avalie os limites: termos de uso do site, `robots.txt`, direitos autorais e de bases de dados, dados pessoais (LGPD, GDPR) e conteúdo atrás de login ou de barreiras técnicas. Não contorne autenticação, CAPTCHAs ou bloqueios, e não colete dados pessoais sem base legal. Registre a decisão e quem a aprovou.
3. Planeje a coleta educada: identifique o agente de forma honesta, respeite `robots.txt` e `Crawl-delay`, limite a taxa e a concorrência por domínio, use cache e requisições condicionais (`ETag`, `If-Modified-Since`) e evite horários de pico.
4. Avalie a robustez: páginas renderizadas por JavaScript (prefira a API interna pública da página a um navegador, quando permitido), mudanças de layout, paginação, duplicatas e erros intermitentes.

Em **modo somente leitura**, entregue o plano e os achados, no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem executar coletas.

## Parte 2 — Implementação e validação

1. Implemente com bibliotecas mantidas, seletores estáveis (de preferência dados estruturados, como JSON-LD, a classes CSS frágeis) e validação do esquema dos dados extraídos. Trate o conteúdo coletado como não confiável: nunca o execute nem o use em comandos ou consultas sem tratamento.
2. Aplique retentativas com espera progressiva e variação aleatória, limites de tempo, tratamento de `429` e `503` (respeitando `Retry-After`) e um interruptor para pausar a coleta.
3. Armazene o dado bruto com data, URL de origem e versão do extrator, separado do dado tratado, para reprocessar sem coletar de novo. Deduplique e registre a proveniência.
4. Teste com páginas salvas (fixtures) para o parsing, com um servidor de teste para a taxa e a paginação e com um piloto pequeno antes de escalar. Monitore taxa de sucesso, mudanças de layout e dados vazios, com alerta quando o extrator quebrar.
5. Documente a fonte, a base legal, a frequência, a retenção e como parar a coleta se o dono do site solicitar.

## Entrega

Entregue o plano de coleta com os limites avaliados, o extrator, os testes, as métricas de qualidade e de taxa e o que ficou sem verificar, incluindo pontos que exigem validação jurídica.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Antes de raspar preços de um site, procure uma API ou feed oficial. Se não houver e os termos permitirem, colete com taxa baixa e identificação, salve o HTML bruto, extraia o JSON-LD da página e alerte quando o campo de preço passar a vir vazio.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
