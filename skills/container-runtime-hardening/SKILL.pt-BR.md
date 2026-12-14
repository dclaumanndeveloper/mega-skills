---
name: container-runtime-hardening
description: "Use when auditing or hardening Docker, Compose, or Kubernetes container runtime permissions, mounts, identities, and network access. Use para revisar e reforçar privilégios, montagens, identidades e acesso de rede de contêineres em execução."
---

# Hardening de contêineres Docker e Kubernetes

## Parte 1 — Leitura e diagnóstico

1. Identifique runtime, versões, sistema operacional e modo de implantação. Revise Dockerfiles, Compose renderizado e manifestos Kubernetes efetivos, incluindo alterações de admissão. Cubra processos principais, jobs, init containers e sidecars.
2. Registre UID/GID, capacidades, escalada de privilégios, perfis de segurança e acesso a recursos do host. Inventarie montagens, sockets de administração, dispositivos, namespaces compartilhados e caminhos que exigem escrita. Confirme permissões de volumes existentes.
3. Mapeie identidades de serviço e permissões efetivas, distribuição de segredos e conexões de entrada e saída necessárias. Identifique dependências de DNS, observabilidade e serviços externos. Verifique quais controles o runtime e o plugin de rede do cluster realmente aplicam.

Em **modo somente leitura**, entregue a matriz `carga | acesso existente | acesso necessário | evidência` e as mudanças propostas. Registre achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Execute cargas com usuário sem privilégios quando compatível. Remova modo privilegiado, capacidades excedentes e acesso ao host. Em contêineres Linux, aplique perfis seccomp suportados e bloqueie a aquisição de novos privilégios com o controle correspondente da plataforma. Documente exceções por carga com responsável e prazo de revisão.
2. Use raiz somente leitura onde a aplicação permitir. Declare volumes graváveis apenas para os caminhos necessários e valide propriedade, permissões e persistência. Restrinja segredos aos contêineres que precisam deles. No Kubernetes, use conta de serviço com RBAC mínimo e desative a montagem automática do token quando dispensável.
3. Em Docker e Compose, separe redes e publique apenas portas necessárias. No Kubernetes, aplique políticas de admissão e de rede compatíveis com o cluster. Quando houver suporte efetivo a políticas de rede, restrinja entrada e saída e libere explicitamente fluxos necessários, como DNS. Verifique os controles em execução.
4. Valide em homologação com recursos inofensivos. Confira usuário, capacidades, escalada, montagens e identidade efetivos. Use um arquivo de teste para confirmar que a escrita funciona no volume autorizado e falha na raiz configurada como somente leitura. Teste conectividade a destinos de teste permitidos e negados, sem usar credenciais reais.
5. Exercite inicialização, probes, operações essenciais, reinício e desligamento. Cubra volumes existentes, jobs e sidecars. No Kubernetes, valide a admissão e as políticas com workloads descartáveis. Ensaie a implantação gradual e a reversão antes de aplicar a configuração aos ambientes autorizados.

## Entrega

Entregue as configurações versionadas, a matriz revisada, as evidências dos testes e o plano de reversão. Liste diferenças de suporte entre ambientes e exceções com prazo.

Consulte `../docker-compose-performance/SKILL.md` para desempenho e `../sbom-and-artifact-provenance/SKILL.md` para origem e assinatura da imagem. Em instalação parcial, use a documentação do runtime e os controles equivalentes do projeto.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para um contêiner que roda como root com o socket do Docker montado, rode como usuário sem privilégios, remova a montagem e as capacidades extras e confirme que a aplicação inicia e passa nos testes.

## Skills relacionadas

- [untrusted-code-execution-sandboxing](../untrusted-code-execution-sandboxing/SKILL.md) para executar código não confiável em sandbox.
- [linux-server-hardening-and-administration](../linux-server-hardening-and-administration/SKILL.md) para o host Linux que executa os contêineres.
