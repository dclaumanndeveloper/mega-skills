---
name: incremental-legacy-modernization
description: "Use when modularizing a legacy monolith or incrementally extracting independent services. Use ao planejar e executar a modernização incremental de sistemas legados."
---

# Modernização incremental de sistemas legados

## Parte 1 — Leitura e planejamento

1. Leia os módulos, os fluxos de negócio, os pontos de entrada, as implantações e as integrações. Mapeie consumidores, dependências, responsáveis pelos dados e transações que atravessam fronteiras.
2. Registre a referência de comportamento, latência, erros e consistência. Escolha um fluxo inicial com fronteira verificável e defina se o objetivo requer modularização interna, extração para um serviço ou uma sequência entre as duas.
3. Defina os contratos que devem continuar compatíveis, a fonte de verdade por etapa, os critérios de avanço e as condições de reversão. Inclua o tratamento de registros gravados durante a coexistência das versões.
4. Entregue o mapa de dependências, o plano incremental e os riscos com evidências. Para pedidos de diagnóstico, encerre após o relatório.

## Parte 2 — Implementação e testes

1. Adicione ou execute testes de caracterização para registrar o comportamento observável antes da mudança. Migre um fluxo por vez, usando uma interface estável para manter os consumidores existentes.
2. Para modularização interna, explicite a API do módulo, mova responsabilidades por fluxo e faça os consumidores usarem essa API. Verifique a direção das dependências e remova acessos internos dispensáveis quando houver cobertura.
3. Para extração, documente a interface do serviço, configure observabilidade e timeouts e valide o tratamento de falhas. Mantenha a responsabilidade de escrita explícita. Quando houver cópia de dados, valide carga inicial, sincronização incremental, exclusões e conciliação antes da troca de origem.
4. Compare os fluxos antigo e novo com dados equivalentes. Em simulações com tráfego espelhado, isole efeitos de escrita e integrações externas. Faça o encaminhamento gradual por uma fronteira controlável quando autorizado.
5. Verifique contratos, consistência, latência, falhas e reversão em ambiente de teste. Se a reversão de tráfego não recuperar o estado dos dados, documente a reconciliação necessária e valide o procedimento antes do avanço.
6. Retire caminhos antigos somente depois de confirmar que os consumidores foram migrados e que os critérios operacionais foram cumpridos. Entregue as alterações, as evidências e o estado de cada etapa.

## Skills relacionadas

- [differential-testing-and-migration-validation](../differential-testing-and-migration-validation/SKILL.md) para comparar os fluxos antigo e novo.
- [progressive-delivery](../progressive-delivery/SKILL.md) para promover mudanças de forma gradual.
