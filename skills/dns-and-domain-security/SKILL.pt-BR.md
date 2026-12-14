---
name: dns-and-domain-security
description: "Use when auditing domain ownership, registrar protection, DNS delegation changes, or secure DNS migrations. Use para proteger domínios, registradores e zonas DNS e validar migrações e desativações."
---

# Proteção de domínios e gestão segura de DNS

## Parte 1 — Leitura e diagnóstico

1. Inventarie domínios, registradores, contas administrativas, zonas públicas e privadas, autoridades, delegações, datas de renovação e responsáveis. Confira contatos de recuperação, autenticação forte, bloqueios e trilha de alterações onde houver suporte.
2. Compare os registros esperados com as respostas autoritativas e recursivas. Cubra endereços IPv4 e IPv6, aliases, curingas, delegações, correio, validação de domínio e emissão de certificados. Verifique registros sem dependência ativa comparando com o inventário autorizado de recursos.
3. Registre TTLs positivos e negativos, dependências de cache, cadeia DNSSEC e registros DS no domínio pai quando aplicável. Identifique impacto sobre web, correio e certificados. Prepare janela, critérios de avanço e reversão.

Em **modo somente leitura**, entregue inventário e matriz `nome | registro | destino esperado | dependência | responsável`. Registre achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Aplique autenticação multifator, acesso administrativo mínimo e alertas para vencimento, mudanças de delegação e contatos. Use bloqueio de transferência e, quando disponível e adequado, bloqueio no registro. Confirme renovação e ensaie a recuperação autorizada sem expor códigos ou credenciais.
2. Exporte a zona e prepare a configuração de destino. Compare registros e comportamentos do provedor, incluindo aliases específicos e respostas negativas. Consulte cada nova autoridade antes de alterar a delegação. Ajuste TTLs com antecedência compatível com os valores já publicados.
3. Em zonas assinadas, siga o procedimento DNSSEC dos provedores para coordenar assinaturas, chaves públicas e registros DS. Considere o TTL do DS e da delegação no domínio pai. Valide a cadeia com resolvedores validadores antes, durante e depois da troca. Pause se a validação falhar.
4. Ensaie migração e reversão em uma zona de teste. Compare respostas de autoridades e de resolvedores distintos. Valide fluxos legítimos de web, correio e TLS onde existirem. Na troca autorizada, mantenha a autoridade e os destinos antigos disponíveis pelo período necessário à expiração dos caches e à reversão.
5. Antes de liberar um recurso desativado, remova ou substitua os registros e delegações relacionados e confirme a mudança nas camadas aplicáveis. Faça a verificação por inventário e consultas DNS, sem tentar registrar ou reivindicar recursos. Monitore divergências após a mudança.

## Entrega

Entregue o inventário, o diff de zona e delegação, evidências de resolução e validação DNSSEC, quando aplicável, e o plano de reversão. Registre dependências e verificações pendentes.

Consulte `../tls-certificate-and-pki-management/SKILL.md` para certificados e `../system-decommissioning/SKILL.md` para desativação. Em instalação parcial, use os procedimentos equivalentes do registrador e do provedor DNS.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Antes de migrar a zona DNS para outro provedor, inventarie todos os registros, replique-os no novo provedor, confirme a resolução antes da troca de delegação e ative o bloqueio de transferência do domínio.
