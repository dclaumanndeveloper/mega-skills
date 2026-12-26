---
name: framework-plugin-development
description: "Use when building an installable plugin, module or adapter for an existing framework: host hook APIs, peer dependencies, scoped registration, boot and teardown, and tests from a separately installed consumer. Use para desenvolver ou atualizar um plugin, módulo ou adaptador instalável de um framework existente, com hooks, dependências do host, encapsulamento, inicialização, encerramento e testes do pacote em aplicativo consumidor separado."
---


# Desenvolvimento de plugins para frameworks

Use esta skill como autor de plugins baseados no contrato público de um host existente. Para projetar pontos de extensão e um gerenciador de plugins no próprio host, use [plugin-extension-architecture](../plugin-extension-architecture/SKILL.md). Para uma regra específica de linter, use [custom-linter-and-static-analysis](../custom-linter-and-static-analysis/SKILL.md).

## Parte 1 — Análise e planejamento

1. Identifique o host instalado, versões suportadas, APIs existentes de plugins, ponto de registro recomendado e formato de módulos. Leia a documentação do host para essas versões; não deduza um ponto de extensão de uma função interna nem declare suporte a versões não testadas.
2. Escolha o hook, adaptador ou API de registro pública e descreva ordem, inicialização, escopo, registros repetidos, ciclo de vida de requisição ou componente, propagação de erros e encerramento. Separe estado por instância de estado compartilhado. Defina o que um segundo registro faz: isolar, rejeitar ou compartilhar intencionalmente.
3. Defina esquema de opções, valores padrão, configurações inválidas e dependências. Declare compatibilidade com o host em peer dependencies quando apropriado; evite empacotar uma segunda cópia do host. Especifique exports públicos, tipos, capacidades e acessos a recursos. Se o host não isola código de terceiros, não prometa isolamento de segurança.
4. Planeje um teste em um consumidor limpo com o artefato empacotado, não com aliases do workspace. Inclua caminho válido, configuração inválida, comportamento de rota irmã e de instância limpa, encerramento e versões representativas testadas do host. Identifique hosts ou casos que o ambiente não consegue testar.

Em **modo somente leitura**, compare contrato público, manifesto, caminho de registro, testes e comportamento real do consumidor; não altere o código da aplicação.

## Parte 2 — Implementação e validação

1. Use somente hooks públicos documentados, a menos que o usuário aceite explicitamente o risco de API privada. Valide opções antes de adquirir recursos, mantenha o registro no escopo adequado, implemente erros previsíveis e libere recursos ou assinaturas no encerramento, inclusive após falhas parciais de inicialização.
2. Implemente o menor plugin com imports/exports explícitos e arquivos de declaração gerados quando aplicável. Fixe dependências no exemplo de desenvolvimento e teste os arquivos efetivamente distribuídos. Documente subpaths do pacote, interoperabilidade e formatos de módulo não suportados.
3. Compile e empacote o plugin, instale-o em um consumidor temporário fora do workspace e invoque a API de registro suportada pelo host. Confira o comportamento antes e depois da ativação. Verifique controles negativos, falha de inicialização, inicializações repetidas quando suportadas e liberação de recursos. Valide exports públicos e tipos no consumidor. Teste a matriz exata de versões do host antes de ampliar as alegações.
4. Execute os testes do consumidor em CI nos alvos relevantes. Mantenha a identidade do mesmo artefato empacotado ao testar um candidato a publicação. Em atualizações, compare versões anterior e atual em consumidores isolados e pare se um comportamento incompatível não tiver sido autorizado explicitamente. Para publicação autorizada, use [release-versioning-and-publishing](../release-versioning-and-publishing/SKILL.md); empacotar ou simular não autoriza publicar.

## Referência executável

Na pasta `scripts/` da skill, com Node.js 24 e npm, execute `npm ci --ignore-scripts --no-audit --no-fund` e depois `npm test`. O exemplo privado TypeScript usa Fastify 5.12.10, compila declarações públicas, empacota em diretório temporário, instala o tarball em consumidor separado com npm ci offline e lockfile (usando o cache preenchido pelo npm ci), verifica tipos dos imports e executa testes de requisições HTTP por injeção. O consumidor não exige publicação no registro nem serviço externo. A referência testa uma versão do host; não comprova todas as versões compatíveis do Fastify ou suporte geral a frameworks.

## Entrega

Entregue contrato do plugin, guia de instalação, evidências do consumidor empacotado, matriz de compatibilidade testada, limitações e instruções de atualização ou remoção. Para revisão ou auditoria completa, entregue relatório técnico consolidado em `.md` e `.pdf` seguindo [project-review-router](../project-review-router/SKILL.md). Em instalação parcial, aplique verificações equivalentes e documente skills ausentes ou alvos não suportados.

### Exemplo

Um plugin Fastify acrescenta um cabeçalho de demonstração somente à rota encapsulada. Registre-o com prefixo, verifique o cabeçalho na rota interna e sua ausência em rota irmã e instância independente, rejeite um rótulo inválido no boot e confirme a execução única do hook de encerramento. Empacote o exemplo e instale-o em um consumidor temporário, em vez de importar o código-fonte do plugin a partir do repositório.

## Skills relacionadas

- [javascript-framework-creation](../javascript-framework-creation/SKILL.md)
- [javascript-framework-evolution](../javascript-framework-evolution/SKILL.md)
- [plugin-extension-architecture](../plugin-extension-architecture/SKILL.md)
- [typescript-strict-typing](../typescript-strict-typing/SKILL.md)
- [release-versioning-and-publishing](../release-versioning-and-publishing/SKILL.md)
