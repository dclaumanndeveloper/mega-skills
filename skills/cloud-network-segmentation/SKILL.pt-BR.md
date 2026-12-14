---
name: cloud-network-segmentation
description: "Use when auditing or enforcing network boundaries across cloud subnets, environments, accounts, or projects. Use para revisar e aplicar segmentação de rede entre sub-redes, ambientes, contas ou projetos na nuvem."
---

# Segmentação de redes em nuvem

## Parte 1 — Leitura e diagnóstico

1. Inventarie redes, sub-redes, rotas efetivas, regras de firewall, balanceadores e endpoints públicos e privados. Inclua IPv4 e IPv6 quando aplicáveis, DNS privado, NAT, peering, VPN e redes de trânsito. Registre responsáveis e associe os controles a cada caminho.
2. Monte com os responsáveis a matriz `origem | destino | porta e protocolo | finalidade | decisão esperada`. Inclua entrada, saída e tráfego entre camadas e ambientes. Cubra administração, DNS, monitoramento, serviços gerenciados e recuperação. Registre identidade do serviço quando a política depender dela.
3. Compare a matriz com alcance efetivo observado em configurações, analisadores nativos e registros de fluxo autorizados. Considere prioridades, regras herdadas, caminhos de retorno e controles com ou sem estado. Identifique alternativas públicas e diferenças entre o caminho normal e o de failover. Registre as limitações das ferramentas e evidências.

Em **modo somente leitura**, entregue topologia, matriz e mudanças propostas. Registre achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Modele as mudanças na infraestrutura como código do projeto. Separe ambientes e camadas conforme a matriz. Limite regras a origens, destinos e portas necessários, prefira endpoints privados quando compatíveis e preserve controles de autenticação e autorização nos serviços.
2. Prepare as novas regras e rotas aprovadas antes de remover permissões antigas. Revise o plano para detectar exposição temporária, perda do caminho administrativo ou alteração no retorno. Valide o acesso autorizado de recuperação fora do caminho que será modificado.
3. Em homologação, execute conexões inofensivas e pontuais entre origens e destinos de teste definidos na matriz. Comprove fluxos permitidos com respostas da aplicação e fluxos negados com evidência de política ou registros quando disponíveis. Diferencie bloqueio de rede de falha de DNS, serviço indisponível ou recusa de autenticação.
4. Verifique DNS privado, rotas de retorno, IPv6 quando habilitado e dependências indiretas. Repita os casos críticos com recursos substituídos, após escalonamento e no destino de failover. Compare os resultados esperados com a configuração efetiva.
5. Aplique em etapas autorizadas e monitore erros de conexão e recusas inesperadas após cada mudança. Defina o limite para interromper e restaure apenas as rotas e regras necessárias para recuperar o serviço. Repita a validação da matriz após a reversão.

## Entrega e limites

Entregue diagrama, matriz revisada, mudanças versionadas, evidências dos fluxos e procedimento de reversão. Registre exceções com responsável e prazo de revisão, além dos caminhos ainda não verificados.

Consulte `../infrastructure-as-code/SKILL.md` para versionamento e implantação e `../container-runtime-hardening/SKILL.md` para controles no runtime de contêineres. ## Skills relacionadas

- [secure-remote-access-and-zero-trust](../secure-remote-access-and-zero-trust/SKILL.md) para o acesso remoto de pessoas e dispositivos.

Em instalação parcial, use os controles e analisadores equivalentes da plataforma.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Se um ambiente de homologação alcança o banco de produção, restrinja as rotas e os grupos de segurança entre as redes, teste que a conexão é negada e que os fluxos legítimos continuam funcionando.
