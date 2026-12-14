---
name: microfrontend-architecture
description: "Use when designing frontend composition with independently deployed route or feature modules. Use ao planejar ou revisar microfrontends com composição e publicação independentes."
---

# Arquitetura de microfrontends

## Parte 1 — Leitura e diagnóstico

1. Mapeie jornadas, responsáveis, rotas e motivos concretos para deploy independente. Compare composição por rota, no servidor ou em tempo de execução no navegador. Avalie o custo em carregamento, disponibilidade, acessibilidade e coordenação de versões. Registre por que a separação resolve a necessidade identificada.
2. Defina o contrato entre a aplicação hospedeira e cada módulo. Inclua versão, rotas e links diretos, navegação, sessão, eventos, layout, foco e comportamento em falha. Atribua responsabilidade pelas dependências compartilhadas, pelo estado e pelos estilos. Verifique a fronteira de confiança dos artefatos carregados e mantenha autorização no servidor.
3. Escolha uma rota piloto e registre as combinações de versões que precisam coexistir. Defina metas de carregamento e critérios de avanço e reversão. Em modo somente leitura, entregue o mapa, os contratos propostos e o plano de ensaio.

## Parte 2 — Implementação e validação

1. Integre a rota piloto pelo mecanismo da plataforma. Preserve URL, consulta, redirecionamentos autorizados, histórico, título e foco. Reutilize `design-system-and-component-library` para identidade visual e interações comuns. Limite APIs compartilhadas às necessárias para o contrato e evite acoplar o estado interno dos módulos.
2. Produza artefatos imutáveis por versão e mantenha explícito o vínculo entre HTML, manifesto e arquivos. Resolva apenas módulos compatíveis e autorizados. Retenha os arquivos referenciados por páginas ainda em cache durante a janela definida de coexistência e reversão. Para composição no navegador, trate código carregado na mesma página como código confiável com acesso ao contexto da aplicação.
3. Teste a rota com acesso direto, recarga e navegação entre módulos. Valide versões mistas da aplicação hospedeira e da rota, sessão, autorização, acessibilidade e carregamento sob falhas de rede. Simule um módulo indisponível, um manifesto anterior e HTML em cache apontando para arquivos antigos. Verifique que o restante da aplicação continua navegável e que a rota afetada exibe o estado previsto.
4. Ensaie a publicação e a reversão só da rota piloto. Verifique se o roteamento volta à versão compatível sem republicar a aplicação inteira e se sessões abertas continuam utilizáveis ou recebem uma recuperação definida. Compare latência, tamanho dos arquivos, erros por versão e impacto nos demais fluxos. Use `monorepo-build-and-ci` para a automação de build quando aplicável.

Entregue o mapa de composição, os contratos e a matriz de compatibilidade, a rota piloto ou proposta e as evidências de publicação, falha e reversão.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para dividir uma interface em módulos de equipes diferentes, defina a composição por rota, as dependências compartilhadas e o contrato entre módulos, e teste a publicação independente de um deles.
