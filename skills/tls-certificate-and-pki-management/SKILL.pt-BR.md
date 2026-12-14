---
name: tls-certificate-and-pki-management
description: "Use when auditing TLS certificates or automating certificate renewal, private CA rollover, trust bundles, and mTLS validation. Use para gerir certificados TLS, renovar cadeias de confiança e planejar trocas de autoridades certificadoras com mTLS."
---

# Gestão de certificados TLS e autoridades certificadoras

## Parte 1 — Leitura e diagnóstico

1. Mapeie as conexões e terminações TLS, incluindo gateways, proxies, balanceadores, serviços e conexões internas. Em mTLS, identifique onde cada ponta apresenta e valida certificados e como essa identidade é associada às permissões do serviço.
2. Inventarie certificados, emissores, intermediárias, âncoras de confiança, nomes ou identidades, usos permitidos, validade e responsáveis. Registre a origem dos pacotes de confiança e identifique clientes com pinning, versões antigas ou períodos offline. Use metadados públicos e preserve as chaves privadas.
3. Identifique a fonte de emissão, a forma de renovação e o mecanismo de recarga por componente. Defina a janela de renovação, os alertas e os critérios para trocar ou remover uma autoridade. Diferencie renovação de certificado final, troca planejada de autoridade e resposta a comprometimento.

Em **modo somente leitura**, entregue a matriz `conexão | identidade | emissor | verificador | método de renovação` e registre achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Automatize emissão e renovação com o gerenciador disponível, como ACME para serviços compatíveis ou uma PKI privada para identidades internas. Restrinja a emissão a nomes, identidades e usos autorizados. Monitore prazo de validade, falhas de renovação e o certificado realmente servido em cada terminação.
2. Em homologação, substitua o certificado final e valide a correspondência com sua chave sem expô-la, cadeia completa, identidade esperada, uso de cliente ou servidor e validade. Confira recarga por instância, novos handshakes e comportamento de conexões persistentes ou reutilizadas.
3. Para uma troca planejada de autoridade, distribua pacotes versionados com a confiança antiga e a nova a todos os verificadores antes de trocar os certificados. Confirme a propagação, incluindo clientes offline quando retornarem. Migre por grupos. Em mTLS, teste as combinações de certificados antigos e novos nos clientes e servidores.
4. Teste com certificados benignos que uma identidade incorreta, uma cadeia não confiável e um certificado vencido sejam rejeitados. Valide revogação quando suportada. Monitore erros de handshake e verifique o estado efetivo antes de retirar a confiança antiga. Defina critérios de reversão que preservem a verificação e a autorização de identidade.
5. Retire a autoridade antiga após comprovar que certificados, clientes e sessões dependentes foram migrados ou drenados. Uma autoridade comprometida exige contenção e substituição conforme o plano de incidente, com decisões explícitas sobre interrupção e remoção de confiança.

## Entrega

Entregue inventário, configuração de emissão e alertas, versões dos pacotes de confiança, evidências por terminação e plano de implantação e reversão. Registre clientes e cenários ainda pendentes.

Consulte `../cryptographic-key-lifecycle/SKILL.md` para chaves gerenciadas e `../incident-response/SKILL.md` para contenção. Em instalação parcial, use os procedimentos equivalentes do provedor e do projeto.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para evitar a expiração de certificados, inventarie-os com as datas, automatize a renovação com alerta antecipado e ensaie a troca de uma autoridade certificadora privada em homologação, com mTLS entre os serviços.
