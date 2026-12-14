---
name: infrastructure-as-code
description: "Use when provisioning, importing, or reviewing infrastructure with Terraform or OpenTofu across Hostinger VPS, Vercel, AWS, Azure, or Google Cloud (e.g. Terraform or OpenTofu, convert hand-made cloud setup to code, import existing resources, configuration drift). Use também para provisionar, importar, revisar e detectar desvios de infraestrutura como código com Terraform ou OpenTofu (p. ex.: Terraform ou OpenTofu, transformar infraestrutura criada à mão em código, importar recursos, desvios de configuração)."
---

# Infraestrutura como código

Implemente configuração versionada para criar ambientes novos ou adotar recursos existentes. Use Terraform ou OpenTofu conforme a stack já adotada e revise o plano antes de aplicar.

**Modo de execução:** em pedidos de revisão ou auditoria, permaneça em modo somente leitura (sem editar arquivos, alterar CI, fazer deploy ou executar mudanças no ambiente) e entregue apenas diagnóstico e plano priorizado. Avance para modo implementação somente quando o pedido autorizar alterações explicitamente.

## 1. Detectar stack e escopo

- Identifique CLI, versões, módulos, providers, backend e pipelines. Confirme conta, organização, projeto, região e ambiente de destino. Reutilize as convenções existentes e fixe versões compatíveis e seus checksums pelo lockfile.
- Consulte o catálogo e a documentação dos providers da versão usada. Confirme suporte a leitura, provisionamento e importação de cada recurso. Identifique quem é responsável pelos recursos compartilhados.
- Separe ambientes pelo mecanismo já adotado, com isolamento de acesso e estado. Configure backend remoto protegido, versionamento e locking quando suportados. Restrinja acesso ao estado e aos planos, que podem conter valores sensíveis.

| Alvo | Escopo a verificar |
| --- | --- |
| Hostinger VPS | Recursos expostos pelo provider ou API suportada. Para configuração dentro da máquina e deploy da aplicação, use a ferramenta existente e [hostinger-auto-deploy](../hostinger-auto-deploy/SKILL.md) quando pertinente. |
| Vercel | Equipe, projeto, domínio e configurações suportadas pelo provider. Use [vercel-auto-deploy](../vercel-auto-deploy/SKILL.md) para a publicação da aplicação. |
| AWS | Conta, regiões e recursos como VPC, compute, banco e armazenamento. |
| Azure | Tenant, subscription, grupos de recursos e serviços utilizados. |
| Google Cloud | Organização, projeto, região, APIs habilitadas e serviços utilizados. |

Para capacidade indisponível no provider, documente a dependência ou use uma integração oficial separada quando adequada. Evite administrar o mesmo recurso por dois fluxos.

## 2. Criar ou importar

- Em ambientes novos, modele os recursos necessários e suas dependências. Defina entradas, saídas e padrões coerentes com o projeto. Use credenciais de escopo mínimo e identidades de CI de curta duração quando disponíveis.
- Para adoção, inventarie IDs e configurações atuais sem alterá-los. Escreva os blocos de recurso e prefira blocos de importação quando suportados. Antes de alterar estado existente, confirme o backend, a identidade do recurso e o mapeamento de endereços. Preserve um ponto de recuperação do estado conforme o backend.
- Após planejar a importação, revise alterações adicionais e ajuste a configuração até manter os recursos adotados como esperado. Use movimentos declarativos para renomes quando suportados. Investigue drift e substituições antes de atribuir controle à nova configuração.

## 3. Planejar, aplicar e verificar

- Execute formatação, inicialização adequada ao ambiente, validação e plano. Relate criações, alterações, substituições e remoções, com impacto, custo relevante e dependências. Trate mudança inesperada de identidade, região ou destino como motivo para interromper.
- Em CI, separe validação de aplicação, proteja credenciais e serialize operações no mesmo estado. Vincule a execução ao commit, backend, ambiente e plano revisados. Regenere o plano se o estado, a configuração ou o alvo mudar. Proteja planos e logs de acesso indevido.
- Detecte desvio (drift) entre o código e o ambiente real com planos periódicos somente de leitura (por exemplo, `plan -detailed-exitcode` em CI agendado), classifique cada diferença como alteração manual indevida, mudança legítima a incorporar ao código ou recurso fora do controle e alerte quem for responsável. Não reaplique para "corrigir" o desvio sem revisar o plano e a autorização, e restrinja mudanças manuais ao que for emergência registrada.
- Aplique apenas dentro da autorização para aquele ambiente e mudança. Confirme explicitamente remoções ou substituições destrutivas. Verifique estado observado, saúde e conectividade dos recursos após aplicar. Se houver falha parcial, consulte estado e provedor e gere um novo plano antes de repetir.
- Entregue código, instruções de execução, evidências do plano e estado da aplicação por ambiente, reportando desvios e riscos no esquema mínimo `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Para reversão, descreva mudanças compensatórias e a recuperação de dados quando necessária. Use [backup-and-recovery](../backup-and-recovery/SKILL.md) para restaurar dados. Em instalações parciais, se alguma skill irmã referenciada não estiver instalada localmente, aplique a verificação mínima equivalente e registre o que ficou fora de escopo ou pendente em vez de falhar.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para adotar um banco existente, confirme o ID e importe para o endereço de recurso correto. Revise o plano para descobrir atributos que causariam substituição. Ajuste a configuração até que a adoção preserve a instância e valide o plano seguinte antes de propor mudanças.

## Skills relacionadas

- [infrastructure-security-policy-as-code](../infrastructure-security-policy-as-code/SKILL.md) para aplicar políticas de segurança como código.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
