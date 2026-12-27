---
name: framework-plugin-development
description: "Use when authoring an installable framework plugin against an existing host API, testing package compatibility and automating npm releases. Use para desenvolver plugins distribuíveis para frameworks existentes, testar integração e automatizar publicação no npm."
---

# Desenvolvimento de plugins para frameworks

## Parte 1 — Análise e planejamento

1. Detecte framework, versão efetiva, runtime e gerenciador pelo manifesto, lockfile e aplicação consumidora. Se faltar um contrato de extensão no núcleo, encaminhe seu desenho a plugin-extension-architecture.
2. Consulte os pontos de extensão públicos e escolha o mecanismo suportado, como gancho, middleware ou interceptador. Mapeie ordem, escopo, isolamento entre instâncias, tratamento de erros e encerramento.
3. Defina matriz de versões do framework, plugin e runtime. Verifique formatos de módulo, tipos e dependências compartilhadas. Limite permissões, dados acessados e integrações externas ao necessário.
4. Planeje configuração, registro, atualização e remoção com um exemplo de comportamento observável no consumidor. Identifique efeitos que precisam ser desfeitos.

Em **modo somente leitura**, preserve o projeto e grave apenas relatórios. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e testes

1. Crie pacote independente com entrada pública, declarações TypeScript e arquivos distribuíveis explícitos. No npm, declare o framework compartilhado em peerDependencies e evite empacotar outra cópia do núcleo.
2. Valide opções antes de instalar ganchos. Isole estado por instância e trate registro duplicado. Automatize o registro pelo mecanismo oficial quando disponível ou forneça função explícita de integração. Evite mutações globais na importação.
3. Implemente a funcionalidade e libere recursos na falha e no encerramento. Documente quando desativar exige reinício. Teste configurações inválidas, colisões, ordem, isolamento e coexistência com outros plugins.
4. Execute npm pack e instale o arquivo gerado em aplicação limpa. Confira tipos, inicialização e efeito real. Teste versões mínimas e recentes suportadas no CI e registre combinações não verificadas.
5. Simule atualização e retorno ao pacote e configuração anteriores. Remova o registro e a dependência e confirme que o aplicativo funciona sem os efeitos do plugin.
6. Implemente SemVer, changelog e publicação automatizada conforme release-versioning-and-publishing. Exija destino autorizado e testes aprovados. Valide o pacote publicado em consumidor limpo.

## Referência executável

Com Bash, Node.js 24 e npm, execute `bash scripts/verify.sh` na pasta da skill. O exemplo privado instala um plugin Fastify 5 em aplicação TypeScript temporária, testa a rota /api/status e o escopo do cabeçalho de cache e remove o pacote.

## Entrega

Entregue pacote, aplicação consumidora, documentação, matriz testada, workflow e reversão. Em instalação parcial, configure CI com evento protegido, instalação limpa, testes e publicação autorizada do mesmo artefato via OIDC quando disponível. Sem autorização, simule.
Em revisão ou auditoria completa, gere relatório técnico em `.md` e `.pdf` seguindo project-review-router ou renderize localmente com resumo, evidências, severidade, ações e limites. Confira os arquivos e informe falhas.

### Exemplo

Registre o plugin de status sob dois prefixos e confirme que cada resposta identifica o serviço correto sem alterar as demais rotas.

## Skills relacionadas

- [plugin-extension-architecture](../plugin-extension-architecture/SKILL.md)
- [javascript-framework-creation](../javascript-framework-creation/SKILL.md)
- [javascript-framework-evolution](../javascript-framework-evolution/SKILL.md)
- [release-versioning-and-publishing](../release-versioning-and-publishing/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
