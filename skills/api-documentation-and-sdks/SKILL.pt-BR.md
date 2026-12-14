---
name: api-documentation-and-sdks
description: "Use when documenting HTTP APIs, validating OpenAPI examples, or generating and maintaining client SDKs. Use ao documentar APIs HTTP e gerar, testar ou manter SDKs de integração."
---

# Documentação de APIs e geração de SDKs

## Parte 1 — Leitura e planejamento

1. Leia as rotas, os esquemas, os testes e a documentação existente. Identifique a fonte de verdade da especificação OpenAPI e as operações destinadas ao público da documentação.
2. Mapeie autenticação, escopos, parâmetros, respostas, erros, paginação, limites e idempotência conforme o comportamento observado. Priorize jornadas de integração e defina quais exemplos precisam rodar em ambiente de teste.
3. Identifique os SDKs existentes, linguagens e runtimes suportados, estratégia de geração, política de versões e canais de distribuição. Defina quais mudanças exigem migração de clientes.
4. Entregue o inventário de divergências, o plano priorizado e os critérios de aceite para documentação, exemplos e SDKs. Encerre aqui para pedidos de auditoria.

## Parte 2 — Implementação e testes

1. Atualize a especificação na fonte de verdade. Preserve identificadores de operação estáveis e documente tipos, respostas de erro e exemplos coerentes com a API. Valide a especificação e verifique a compatibilidade com versões em uso.
2. Crie uma referência navegável e um guia de integração com exemplos executáveis. Use dados fictícios e credenciais fornecidas pelo ambiente de teste. Mostre como configurar autenticação, ler erros e percorrer páginas quando aplicável.
3. Gere SDKs a partir de uma versão identificada do contrato com ferramentas e configurações versionadas. Preserve pontos de extensão para código manual e proteja APIs públicas contra alterações involuntárias de nomes e tipos.
4. Configure o CI para validar contrato e exemplos, detectar artefatos gerados desatualizados e compilar ou empacotar cada SDK suportado. Execute testes de integração com um ambiente controlado. Cubra sucesso, autenticação, erros, paginação e comportamento de timeout e retentativas quando implementados.
5. Documente versões compatíveis da API e dos SDKs, mudanças incompatíveis e passos de migração. Verifique a instalação do pacote gerado em um projeto limpo e publique somente quando a publicação estiver autorizada.
6. Entregue a especificação, a referência, os exemplos e os SDKs dentro do escopo, com evidências de validação e instruções para regenerar os clientes.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Ao documentar a API de pedidos, gere a referência a partir do contrato OpenAPI, execute cada exemplo contra o ambiente de teste na CI, publique um SDK em TypeScript gerado do mesmo contrato e acompanhe uma mudança incompatível com uma nota de migração e uma nova versão principal.

## Skill relacionada

- [api-contract-compatibility](../api-contract-compatibility/SKILL.md) para identificar alterações incompatíveis antes do release.
- [rest-api-design](../rest-api-design/SKILL.md) para o desenho do contrato que será documentado.
- [api-product-and-developer-portal](../api-product-and-developer-portal/SKILL.md) para o portal e a jornada do desenvolvedor.

## Skills relacionadas

- [cli-design-and-development](../cli-design-and-development/SKILL.md) para projetar e publicar CLIs.
- [documentation-site-and-docs-as-code](../documentation-site-and-docs-as-code/SKILL.md) para o site de documentação, a navegação, as versões e a publicação.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
