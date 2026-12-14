---
name: react-native-expo-performance
description: "Use when diagnosing or improving performance in Expo or React Native projects with maintained native configuration (e.g. slow Expo or React Native app, janky list scrolling, startup time, battery and bundle size). Use ao medir e corrigir gargalos de desempenho em Expo e React Native (p. ex.: app Expo ou React Native lento, lista que trava ao rolar, tempo de inicialização, bateria e tamanho do bundle)."
---

# Desempenho em React Native e Expo

## Parte 1 — Leitura e diagnóstico

1. Identifique as versões do React Native e do Expo SDK quando aplicável, a arquitetura, o motor JavaScript, os módulos nativos e os sistemas suportados. Leia os perfis de build e descubra se a configuração nativa é gerada ou mantida pelo projeto.
2. Escolha jornadas críticas, como primeira abertura, navegação, listas longas e animações. Registre dispositivo, versão do sistema, build, dados, rede e estado de cache. Meça em build de release ou variante equivalente de perfil e indique as diferenças.
3. Meça inicialização até o primeiro conteúdo útil, fluidez, latência de interação e memória conforme a jornada. Use ferramentas compatíveis com a versão, como React Native DevTools, Perfetto ou Instruments. Relacione cada achado ao JavaScript, à renderização nativa, à rede ou ao armazenamento com evidência.
4. Entregue a referência, os gargalos priorizados e critérios de aceite. Em pedidos de auditoria, encerre após o relatório.

## Parte 2 — Implementação e testes

1. Em Expo, preserve o fluxo de build adotado. Quando o projeto gerar a configuração nativa, aplique alterações duráveis no app config ou em config plugins. Valide o resultado no build apropriado em dispositivo, incluindo dependências nativas quando usadas.
2. Em projetos com configuração nativa mantida, revise os perfis Android e iOS e use ferramentas nativas quando a evidência apontar custo fora do JavaScript. Valide alterações em Gradle, Xcode ou dependências nativas nas plataformas afetadas.
3. Corrija o gargalo observado. Em listas, revise virtualização, chaves e custo por item. Em imagens, revise dimensões, decodificação e cache. Em animações e inicialização, adie trabalho dispensável sem alterar a interação ou o primeiro conteúdo esperado.
4. Compare a versão anterior e a candidata com os mesmos dispositivos e condições, incluindo inicialização a frio e a quente quando pertinente. Repita medições, registre a variação e teste rolagem, gestos, navegação e estados de erro nas jornadas afetadas.
5. Entregue as alterações, os resultados por dispositivo e plataforma, o procedimento de reprodução e o que ficou sem verificação.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se uma lista rola com travamentos, meça com o perfilador, troque por uma lista virtualizada com itens memorizados, evite renderizações desnecessárias e compare a taxa de quadros antes e depois em um aparelho de entrada.

## Referência e skills relacionadas

- [Vercel Agent Skills — React Native Skills](https://github.com/vercel-labs/agent-skills/tree/main/skills/react-native-skills) para práticas de desempenho e composição móvel. Esta skill acrescenta comparação reproduzível em dispositivos e orientações para Expo e configuração nativa mantida.
- [react-component-composition](../react-component-composition/SKILL.md) para refatorações de APIs de componentes.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
