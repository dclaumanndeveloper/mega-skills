---
name: typescript-strict-typing
description: "Use when adopting or tightening strict TypeScript: tsconfig strict options, removing any, narrowing and type guards, validating untyped input at runtime, discriminated unions, and typed API boundaries (e.g. enable strict mode, too many any, type error I cannot fix, as casts everywhere, migrate JavaScript to TypeScript). Use para adotar ou endurecer TypeScript estrito: opções strict do tsconfig, eliminar any, estreitamento de tipos, validação de entrada em tempo de execução, uniões discriminadas e fronteiras de API tipadas (p. ex.: ligar o modo strict, any demais, erro de tipo que não resolvo, casts com as por toda parte, migrar JavaScript para TypeScript)."
---

# Tipagem estrita em TypeScript

Para runtime Node de aplicações, streams e cancelamento, use [nodejs-runtime-and-streams](../nodejs-runtime-and-streams/SKILL.md).

Esta skill trata do **sistema de tipos e das configurações do compilador**. Use [code-refactoring-and-safe-restructuring](../code-refactoring-and-safe-restructuring/SKILL.md) para reestruturar sem mudar o comportamento, [api-contract-compatibility](../api-contract-compatibility/SKILL.md) para contratos compartilhados com outros consumidores, [react-component-composition](../react-component-composition/SKILL.md) para APIs de componentes e [llm-structured-outputs-and-tool-contracts](../llm-structured-outputs-and-tool-contracts/SKILL.md) para saídas de modelos.

Para automatizar a detecção recorrente de violações com regras próprias de lint, use [custom-linter-and-static-analysis](../custom-linter-and-static-analysis/SKILL.md).

## Parte 1 — Leitura e planejamento

1. Leia o `tsconfig.json` e cada configuração estendida ou por pacote. Registre `strict` e seus componentes, `noUncheckedIndexedAccess`, `exactOptionalPropertyTypes`, `noImplicitOverride`, `useUnknownInCatchVariables`, as opções de módulo e alvo, a versão do TypeScript e como o build, os testes e o editor chamam o compilador.
2. Rode `tsc --noEmit` e conte os erros por regra e por diretório. Conte `any`, casts com `as`, `@ts-ignore`, `@ts-expect-error` e asserções não nulas (`!`) para obter a linha de base.
3. Identifique as fronteiras por onde entram dados sem tipo: corpos HTTP, query strings, armazenamento, variáveis de ambiente, filas de mensagens, `JSON.parse` e bibliotecas de terceiros sem tipos.
4. Planeje a migração por pacote ou pasta. Ligue as opções uma de cada vez, ou use uma configuração mais estrita separada para os caminhos migrados, para manter a branch principal verde.

Em **modo somente leitura**, entregue a linha de base e o plano no esquema `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada` e deixe o código intacto.

## Parte 2 — Implementação e validação

1. Troque `any` por `unknown` nas fronteiras e estreite com guardas de tipo, verificações `in`, `typeof` e `switch` exaustivos. Use uma verificação com `never` para que acrescentar um membro à união quebre o build onde ele não for tratado.
2. Valide os dados externos em tempo de execução com uma biblioteca de esquemas ou guardas escritas à mão e derive o tipo estático do esquema para que os dois não divirjam. Não use `as` para afirmar uma forma que nunca foi verificada.
3. Modele estados com uniões discriminadas em vez de campos opcionais que precisam ser definidos juntos. Use `readonly`, `as const` e `satisfies` para manter tipos literais e pegar erros de digitação sem alargar o tipo.
4. Tipe explicitamente assinaturas de funções, exports públicos e resultados de erro. Use genéricos com restrições em vez de `any` e evite sobrecargas e tipos condicionais mais difíceis de ler que o problema que resolvem.
5. Para cada supressão que restar, use `@ts-expect-error` com o motivo, de modo que falhe quando o problema for corrigido. Adicione uma regra de lint ou verificação no CI que bloqueie novos `any` e supressões sem explicação e acompanhe a contagem.
6. Verifique com `tsc --noEmit`, a suíte de testes e o linter. Confirme que o comportamento em execução não mudou e que as declarações geradas (`.d.ts`) continuam compatíveis para quem consome a biblioteca.

## Entrega

Entregue as mudanças na configuração do compilador, as contagens de erros e de `any` antes e depois, a validação de fronteiras acrescentada, as supressões restantes com motivos e a regra de CI que mantém o código estrito.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para ligar `strict` em uma API Node com 200 arquivos, comece com `strict` nas pastas novas e migradas, tipe `req.body` como `unknown`, valide com um esquema, derive do esquema o tipo de entrada do handler, corrija os erros resultantes pasta a pasta e adicione uma verificação de CI que falhe em novos `any`.

## Skills relacionadas

- [code-refactoring-and-safe-restructuring](../code-refactoring-and-safe-restructuring/SKILL.md) para mudar a estrutura sem mudar o comportamento.
- [api-contract-compatibility](../api-contract-compatibility/SKILL.md) para conferir que os contratos tipados continuam compatíveis.
- [react-component-composition](../react-component-composition/SKILL.md) para tipar props e a composição de componentes.
- [llm-structured-outputs-and-tool-contracts](../llm-structured-outputs-and-tool-contracts/SKILL.md) para validar a saída de modelos contra esquemas.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
