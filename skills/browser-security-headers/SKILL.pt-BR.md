---
name: browser-security-headers
description: "Use when auditing or deploying browser security response policies such as CSP, frame restrictions, HSTS, and CORS. Use para revisar e implantar CSP, restrições de incorporação, HSTS e CORS na resposta entregue ao navegador."
---

# Cabeçalhos e políticas de segurança do navegador

## Parte 1 — Leitura e diagnóstico

1. Identifique as camadas que definem cabeçalhos, incluindo aplicação, proxy e CDN. Inspecione a resposta final de páginas HTML, APIs, redirecionamentos e erros. Compare valores servidos com cache frio e quente e registre sobrescritas, duplicações e diferenças por rota.
2. Inventarie scripts, estilos, fontes, workers, iframes e conexões necessários. Documente quais sites podem incorporar a aplicação e quais origens precisam ler as respostas da API, incluindo login federado e pagamentos.
3. Confirme a cobertura de HTTPS no domínio e nos subdomínios e a responsabilidade sobre cada um. Identifique dependências de HTML em cache antes de escolher CSP com nonce. Defina rotas piloto, fluxos críticos, critérios de avanço e condições de reversão.

Em **modo somente leitura**, entregue a matriz `rota | política efetiva | dependência legítima | ajuste proposto` e os achados no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Introduza CSP com `Content-Security-Policy-Report-Only` quando houver risco de regressão, preservando a política de bloqueio existente. Use origens específicas e hashes para conteúdo estável ou nonces criptograficamente aleatórios e únicos por resposta. Se usar nonce, garanta coerência entre HTML e cabeçalho e impeça a reutilização de respostas com o mesmo nonce por cache compartilhado. Limite volume e retenção dos relatórios e remova dados sensíveis antes de armazená-los.
2. Configure `frame-ancestors` por resposta HTML conforme os incorporadores autorizados. Avalie `X-Content-Type-Options`, `Referrer-Policy` e `Permissions-Policy` conforme os tipos e recursos da aplicação. Sirva HSTS por HTTPS depois de validar certificados e redirecionamentos. Comece com duração curta. Amplie o prazo e considere subdomínios ou preload somente após checar cobertura e reversão.
3. Configure CORS por rota com origens, métodos e cabeçalhos necessários. Para respostas com credenciais, use origem explícita validada. Se a resposta variar conforme `Origin`, configure `Vary: Origin` ou isolamento equivalente também na CDN. Verifique o preflight e mantenha autenticação, autorização e proteção contra CSRF conforme o fluxo.
4. Valide a resposta no navegador com páginas e origens de teste inofensivas. Cubra login, pagamento ou incorporação quando existirem e confirme o comportamento esperado para recursos, origens e frames fora da política. Confira redirecionamentos, erros, revalidação e cache na CDN.
5. Ative o bloqueio de CSP no piloto após revisar relatórios e fluxos legítimos. Observe regressões antes de ampliar a cobertura. Documente a reversão da CSP e do cache e considere a duração já armazenada nos navegadores ao planejar mudanças de HSTS.

## Entrega

Entregue as configurações versionadas, a matriz por rota, evidências dos testes no navegador e um plano de implantação e reversão. Registre navegadores e fluxos pendentes.

Consulte `../authentication-and-session-management/SKILL.md` para sessões e `../secure-redundant-apis/SKILL.md` para controles de API. Em instalação parcial, use as políticas e os testes equivalentes do projeto.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para um site sem CSP, comece em modo de relatório, observe as violações reais, ajuste a política, ative a imposição por etapas e confirme na resposta final entregue pelo CDN que os cabeçalhos chegam ao navegador.
