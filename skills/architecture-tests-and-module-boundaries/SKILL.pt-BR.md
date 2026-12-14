---
name: architecture-tests-and-module-boundaries
description: "Use when auditing or enforcing module boundaries in modular monoliths or multi-service monorepos. Use ao mapear dependências e automatizar testes de arquitetura no CI."
---

# Testes de arquitetura e fronteiras entre módulos

## Parte 1 — Leitura e planejamento

1. Leia as decisões arquiteturais, manifests, configurações de build e pontos de entrada. Mapeie módulos, serviços, bibliotecas compartilhadas e interfaces públicas. Identifique dependências diretas e transitivas relevantes.
2. Defina as dependências permitidas, a direção entre camadas, quais interfaces podem ser consumidas e quando ciclos são proibidos. Em monorepos, mapeie também os contratos publicados entre serviços e as dependências de código gerado.
3. Compare as regras com o grafo atual. Registre cada violação com origem, destino e regra. Identifique dependências dinâmicas, configuração de runtime e outras relações que a análise estática pode deixar de observar.
4. Entregue a matriz de dependências, os achados e o plano de adoção. Em pedidos de revisão, encerre após o relatório.

## Parte 2 — Implementação e testes

1. Reutilize o runner ou analisador da stack, como ArchUnit ou dependency-cruiser. Resolva imports e aliases com a configuração real do build. Cubra as fontes de produção e defina regras próprias para testes e código gerado quando necessário.
2. Em monólitos modulares, verifique ciclos, direção entre camadas e acessos diretos a implementações internas. Em monorepos com serviços, verifique que cada consumidor usa contratos ou pacotes públicos e que as bibliotecas compartilhadas respeitam as dependências permitidas.
3. Quando houver violações legadas, registre uma referência por regra, origem e destino com justificativa, responsável e prazo. Configure o CI para identificar violações novas mesmo quando a quantidade total permanece igual. Remova registros resolvidos ao corrigir as violações.
4. Teste um exemplo permitido e um proibido para cada regra prioritária. Confira que a análise resolve aliases e detecta ciclos e dependências indiretas no escopo definido. Combine análise estática com testes de integração ou evidências operacionais para regras que dependam do runtime.
5. Execute as verificações localmente e no CI quando disponível. Entregue a configuração, os resultados, as exceções registradas e as instruções para reproduzir cada falha.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Em um monólito modular, declare que o módulo de faturamento só pode depender da interface pública de pedidos, escreva um teste de arquitetura que falha ao importar classes internas, registre as violações atuais como linha de base e passe a bloquear no CI apenas as novas.

## Skills relacionadas

- [incremental-legacy-modernization](../incremental-legacy-modernization/SKILL.md) para migrar módulos e serviços gradualmente.
- [monorepo-build-and-ci](../monorepo-build-and-ci/SKILL.md) para mapear builds e dependências em monorepos.
- [modular-monolith-design](../modular-monolith-design/SKILL.md) para desenhar os módulos cujas fronteiras essas regras protegem.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
