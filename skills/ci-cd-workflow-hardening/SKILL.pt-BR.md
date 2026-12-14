---
name: ci-cd-workflow-hardening
description: "Use when auditing or hardening CI/CD workflows, pull request trust boundaries, runner isolation, pipeline permissions, or deployment identity. Use para auditar e reforçar pipelines de CI/CD, permissões, isolamento de runners e identidades de deploy."
---

# Proteção de pipelines de CI/CD

Use em GitHub Actions, GitLab CI, Azure Pipelines e plataformas equivalentes. Confirme as permissões efetivas na plataforma, incluindo configurações da organização, do projeto e dos ambientes.

## Parte 1 — Leitura e diagnóstico

1. Inventarie gatilhos, referências, workflows reutilizados, jobs, runners e ambientes. Registre quem pode alterar o código executado em cada job e quais tokens, segredos, permissões de rede e credenciais de deploy esse job recebe.
2. Trace os dados que cruzam limites de confiança. Inclua entradas de pull requests, parâmetros, outputs, caches e artefatos. Identifique onde jobs de release ou deploy consomem dados gerados sob permissões menores e como validam a origem.
3. Compare as permissões declaradas com as efetivas. Revise proteções de branches e ambientes, aprovação de releases, vida útil de credenciais e isolamento de runners. Catalogue ações, imagens e templates de terceiros e como suas versões são verificadas e atualizadas.

Em **modo somente leitura**, entregue a matriz `gatilho | código executado | identidade | recursos acessíveis`, os achados e um plano de correção priorizado. Registre achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Separe jobs que executam código de contribuições externas dos jobs privilegiados. Restrinja os primeiros a tokens mínimos, runners isolados e recursos descartáveis. Faça releases a partir de revisões autorizadas de referências protegidas. Trate entradas externas como dados e mantenha-as fora de comandos interpolados.
2. Defina permissões mínimas por job e remova credenciais desnecessárias. Para deploy, use OIDC quando suportado e restrinja a confiança no provedor por identidade do repositório ou projeto, audiência, referência ou ambiente autorizado conforme as claims verificáveis. Use credenciais de curta duração e ambientes protegidos por aprovações.
3. Fixe ações e templates externos em revisões imutáveis e imagens em digests. Preserve a revisão de atualizações. Separe caches por nível de confiança e faça jobs privilegiados aceitarem apenas artefatos de origem e digest verificados. Prefira runners efêmeros para código externo e mantenha runners privilegiados dedicados a jobs confiáveis.
4. Valide em projeto ou ambiente descartável. Use jobs inofensivos de branch protegida, PR interno e PR de fork quando aplicável. Confira as permissões efetivas, a ausência de credenciais reais e a recusa de acesso a um recurso de teste por uma identidade sem permissão.
5. Ensaie o fluxo de publicação em homologação. Verifique aprovação do ambiente, identidade esperada e digest do artefato. Teste a rejeição de artefato de origem diferente com fixtures benignas e confirme que cancelamentos e novas tentativas não deixam credenciais, processos ou arquivos no runner.

## Entrega

Entregue a matriz revisada, as mudanças no pipeline, evidências de validação e um plano de reversão. Marque configurações externas à versão do código e controles ainda não verificados.

Consulte `../secrets-and-credential-management/SKILL.md` para rotação e `../sbom-and-artifact-provenance/SKILL.md` para assinatura e atestações. Em instalação parcial, use os controles equivalentes do projeto e a documentação da plataforma.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se um workflow executa código de um PR de fork com acesso a segredos, separe a validação sem segredos da publicação, restrinja as permissões do token ao mínimo e fixe as ações de terceiros por versão imutável.
