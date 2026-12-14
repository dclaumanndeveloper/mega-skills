---
name: sentry-error-monitoring-and-triage
description: "Use when instrumenting or triaging Sentry errors for web, API, or mobile applications. Use ao configurar captura de erros, validar releases ou triar ocorrências no Sentry."
---

# Instrumentação e triagem de erros com Sentry

## Parte 1 — Leitura e diagnóstico

1. Identifique aplicações, SDKs, projetos Sentry, ambientes e versões publicadas. Revise pontos de captura, agrupamento, amostragem, filtros de dados e associação entre eventos e releases.
2. Para triagem, restrinja a consulta ao projeto e período relevantes. Compare versões, volume, usuários afetados e primeiras ocorrências. Examine a pilha e as evidências disponíveis, distinguindo causa confirmada de hipótese.
3. Verifique onde source maps e símbolos de depuração são gerados e publicados. Identifique quais campos podem conter dados pessoais, credenciais ou conteúdo sensível e quais alertas já existem.
4. Entregue achados, prioridades e critérios de aceite. Em auditoria ou triagem somente leitura, encerre com o relatório e links de evidência sem dados sensíveis.

## Parte 2 — Implementação e testes

1. Reutilize a integração existente quando adequada. Configure o SDK para capturar erros com contexto mínimo e identifique ambiente e versão. Preserve o tratamento de erros da aplicação e evite reportar duas vezes a mesma exceção.
2. Para web, associe source maps ao JavaScript distribuído pelo mecanismo suportado pelo SDK e pelo build. Para APIs, padronize a captura nas fronteiras relevantes e verifique correlação com logs sem incluir payloads sensíveis.
3. Para Android e iOS, publique os artefatos de depuração aplicáveis, como arquivos de mapeamento Android e dSYMs, vinculados ao build correspondente. Quando houver código JavaScript empacotado no app, valide também a resolução das pilhas JavaScript.
4. Restrinja credenciais de upload ao CI e aplique filtragem de dados antes do envio. Defina alertas por impacto, ambiente e volume, respeitando canais e permissões autorizados.
5. Em homologação autorizada, gere um erro sintético por plataforma disponível. Confira ambiente, release, agrupamento, pilha resolvida e ausência de dados sensíveis. Registre alterações, evidências e plataformas sem validação.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para um app web, configure a captura de erros com a versão do release e os mapas de fonte, remova dados pessoais dos eventos e triagem os erros por frequência e impacto nos usuários.

## Referência e skill relacionada

- [OpenAI Skills — Sentry](https://github.com/openai/skills/tree/main/skills/.curated/sentry) para consulta e triagem. Esta skill acrescenta instrumentação e validação de builds web e móveis.
- [incident-monitoring-setup](../incident-monitoring-setup/SKILL.md) para integrar alertas aos fluxos de incidentes.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.

Consulte [mobile-app-observability](../mobile-app-observability/SKILL.md).
