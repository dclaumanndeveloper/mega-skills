---
name: javascript-framework-creation
description: "Use when creating a new JavaScript or TypeScript framework with its own runtime, lifecycle, public contracts and first automated npm release. Use para criar um framework próprio em JavaScript ou TypeScript do zero e automatizar a primeira publicação no npm."
---

# Criação de frameworks JavaScript e TypeScript

Para runtime Node de aplicações, streams e cancelamento, use [nodejs-runtime-and-streams](../nodejs-runtime-and-streams/SKILL.md).

Para criar um gerador de projetos com npm create e templates configuráveis, use [framework-scaffolding-and-project-generators](../framework-scaffolding-and-project-generators/SKILL.md).

Para implementar um plugin instalado separadamente em um framework existente, use [framework-plugin-development](../framework-plugin-development/SKILL.md).
Para um parser de linguagem, transformação intermediária ou gerador de código, use [compiler-and-transpiler-development](../compiler-and-transpiler-development/SKILL.md).

## Parte 1 — Análise e planejamento

1. Confirme que o produto é um framework que controla a execução do código consumidor. Identifique domínio, problema, público, ambiente (servidor, navegador ou ambos) e um caso de uso mínimo. Para evoluir um framework existente, use javascript-framework-evolution.
2. Detecte linguagem, gerenciador, lockfile, workspaces e CI. Defina versões suportadas, formatos de módulo e limites entre núcleo, adaptadores e extensões. Justifique pacotes separados e evite dependências obrigatórias para integrações opcionais.
3. Especifique configuração, inicialização, ordem dos ganchos, tratamento de falhas, descarte e API pública a partir de um exemplo de consumo. Defina o que permanece interno e quais contratos terão garantia de compatibilidade.
4. Confira nome, escopo, titularidade, licença, visibilidade, registro e política de lançamento. Não presuma que um nome disponível autoriza a publicação.

Em **modo somente leitura**, grave apenas relatórios. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e testes

1. Implemente um caminho completo de uso com núcleo isolado por instância, configuração validada, adaptador de referência e encerramento seguro. Teste inicialização parcial, erros em ganchos, isolamento entre instâncias e descarte repetido.
2. Configure build reproduzível, declarações de tipos e package.json com name, version, license, repository, engines, exports, types e files. Declare peerDependencies apenas para dependências compartilhadas com o consumidor. Suporte import e require somente quando implementados e testados.
3. Crie aplicação mínima, guia de início rápido, referência da API e política de compatibilidade. Teste o exemplo instalado a partir do pacote gerado, fora do workspace e sem atalhos locais. Confira tipos, subcaminhos públicos e bloqueio de módulos internos.
4. Implemente no projeto consumidor desta skill a automação npm descrita em release-versioning-and-publishing. Configure o primeiro lançamento conforme os recursos da conta. Se o vínculo confiável exigir pacote existente, documente a etapa inicial autorizada e teste o restante sem publicar.
5. Simule tag divergente, versão ocupada e falha de teste. Comprove que bloqueiam o envio. Verifique uma instalação limpa em cada ambiente suportado antes da primeira versão estável.

## Entrega

Entregue código, exemplo funcional, documentação, pacote testado, workflow e evidências. Em instalação parcial, implemente CI com evento protegido autorizado, versão conferida, testes, `npm pack`, instalação limpa e publicação automática do mesmo arquivo via OIDC quando disponível. Sem autorização, limite-se à simulação.
Em revisão ou auditoria completa, gere relatório técnico em `.md` e `.pdf` seguindo project-review-router ou renderize localmente com resumo, evidências, severidade, ações e limites. Confira os arquivos e informe falhas.

### Exemplo

Para um framework HTTP, faça o núcleo chamar os manipuladores registrados pelo aplicativo. Instale o pacote em um projeto vazio e confira se a rota responde e o servidor encerra sem manter recursos abertos.

## Skills relacionadas

- [release-versioning-and-publishing](../release-versioning-and-publishing/SKILL.md)
- [javascript-framework-evolution](../javascript-framework-evolution/SKILL.md)
- [plugin-extension-architecture](../plugin-extension-architecture/SKILL.md)
- [typescript-strict-typing](../typescript-strict-typing/SKILL.md)
- [monorepo-build-and-ci](../monorepo-build-and-ci/SKILL.md)
