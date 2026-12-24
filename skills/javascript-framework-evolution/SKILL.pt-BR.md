---
name: javascript-framework-evolution
description: "Use when maintaining an existing JavaScript or TypeScript framework as its author, evolving runtime contracts, migrating consumers and automating npm upgrades. Use para atualizar um framework próprio já publicado, validar compatibilidade e automatizar novas versões no npm."
---

# Atualização de frameworks JavaScript e TypeScript

## Parte 1 — Análise e planejamento

1. Confirme pacote, mantenedor e mudança desejada. Se o objetivo for somente atualizar uma dependência de uma aplicação, use dependency-update-automation. Detecte workspaces, ferramentas de versão e automações existentes.
2. Identifique a versão de referência pelo canal do npm e confirme nome, registro, versão exata, integridade e commit correspondente. Sem acesso, use artefato confiável fornecido e registre o limite da comparação.
3. Inventarie exports, tipos, configurações padrão, ganchos, erros, extensões, runtimes e versões de pares suportadas. Selecione aplicações representativas e registre resultados antes da mudança.
4. Classifique impactos pela política SemVer e pelo contrato consumido. Considere remoção de suporte, alterações de comportamento e restrições de tipos. Planeje depreciação, transição e retorno à versão estável.

Em **modo somente leitura**, grave apenas relatórios. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e testes

1. Reproduza o problema ou fixe o comportamento esperado em testes. Altere o núcleo e os adaptadores afetados. Mantenha compatibilidade quando prometida e forneça avisos de depreciação com alternativa e prazo.
2. Gere o pacote candidato e instale referência e candidato em projetos limpos separados. Execute os mesmos testes de compilação, tipos, inicialização, extensões, encerramento e desempenho. Bloqueie regressões inesperadas e documente diferenças intencionais.
3. Para mudanças incompatíveis, teste a migração de uma aplicação antiga com exemplos antes e depois. Se automatizar a transformação, ofereça simulação, preserve alterações locais e teste uma segunda execução sem mudanças adicionais.
4. Atualize versões, intervalos de dependências internas, lockfile, changelog e guia de migração. Implemente ou ajuste o fluxo npm de release-versioning-and-publishing sem criar publicadores concorrentes.
5. Para mudanças de risco, publique uma prévia autorizada em next, instale a versão exata em consumidores e confira que latest permaneceu intacto. Teste novamente o pacote estável com sua própria versão. Promova apenas após os critérios aprovados.
6. Simule falha parcial e reexecução. Registre a versão anterior de cada canal. Em incidente, prepare correção com versão inédita e retorno autorizado do canal. Oriente consumidores com versão fixada a atualizar explicitamente.

## Entrega

Entregue alterações, matriz antes/depois, diferenças de API, migração, workflow, evidências e recuperação. Em instalação parcial, configure CI com evento protegido autorizado, validação de versão, testes, `npm pack`, instalação limpa e publicação automática do mesmo arquivo via OIDC quando disponível. Sem autorização, simule.
Em revisão ou auditoria completa, gere relatório técnico em `.md` e `.pdf` seguindo project-review-router ou renderize localmente com resumo, evidências, severidade, ações e limites. Confira os arquivos e informe falhas.

### Exemplo

Ao substituir um gancho público, teste uma extensão antiga durante a depreciação e outra migrada na próxima versão principal. Bloqueie a promoção se a extensão migrada falhar.

## Skills relacionadas

- [release-versioning-and-publishing](../release-versioning-and-publishing/SKILL.md)
- [javascript-framework-creation](../javascript-framework-creation/SKILL.md)
- [dependency-update-automation](../dependency-update-automation/SKILL.md)
- [differential-testing-and-migration-validation](../differential-testing-and-migration-validation/SKILL.md)
