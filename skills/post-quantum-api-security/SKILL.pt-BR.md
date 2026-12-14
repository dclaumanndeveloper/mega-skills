---
name: post-quantum-api-security
description: Use when building a secure API, hardening an existing API, or planning post-quantum migration for TLS, signatures, or encryption key management. Use também para auditar ou reforçar segurança de APIs, TLS, assinaturas e criptografia pós-quântica.
---

# Segurança de APIs e criptografia pós-quântica

Implemente controles de segurança da API e avalie a migração pós-quântica por componente. Baseie cada decisão no risco, no tempo de proteção exigido e no suporte verificável da infraestrutura e dos consumidores.

**Modo de execução:** em pedidos de revisão ou auditoria, permaneça em modo somente leitura (sem editar arquivos, alterar CI, fazer deploy ou executar mudanças no ambiente) e entregue apenas diagnóstico e plano priorizado. Avance para modo implementação somente quando o pedido autorizar alterações explicitamente.

## 1. Identificar escopo e risco

- Detecte framework, runtime, bibliotecas, clientes, gateway, proxies e serviço de chaves. Mapeie cada trecho de transporte e onde o TLS termina, além de assinaturas, webhooks, bancos, backups e mecanismos de encapsulamento de chaves. Registre versões e responsáveis sem expor segredos.
- Em APIs novas, defina o contrato, as fronteiras de confiança e os controles desde o início. Em APIs existentes, verifique o comportamento e as configurações atuais, identifique consumidores legados e preserve contratos durante a migração planejada.
- Priorize comunicações confidenciais cujo conteúdo precisa permanecer protegido por anos e assinaturas que precisam ser verificadas a longo prazo.

## 2. Implementar controles da API

- Valide a identidade e os tokens com a biblioteca do projeto. Aplique autorização por operação, recurso e tenant no servidor. Valide payloads, limites e formatos. Use acesso parametrizado a dados, limitação de recursos e mensagens de erro que preservem dados sensíveis.
- Proteja os trechos cliente–gateway e gateway–serviço conforme suas fronteiras de confiança. Configure quais proxies podem fornecer cabeçalhos encaminhados e descarte valores fornecidos diretamente por clientes. Valide certificados e identidades também nas conexões internas.
- Para webhooks, use um protocolo de autenticação ou assinatura documentado. Verifique integridade, origem, janela temporal e unicidade do identificador antes de processar. Vincule chaves e algoritmos permitidos ao emissor e planeje a rotação com uma janela delimitada.
- Armazene chaves em KMS, HSM ou serviço de segredos adequado. Defina permissões, rotação, revogação e auditoria. Preserve dados sensíveis em logs e métricas.

## 3. Aplicar criptografia pós-quântica onde houver suporte

| Superfície | Decisão |
| --- | --- |
| Transporte TLS | Use um perfil híbrido de troca de chaves suportado pelo protocolo e pelas versões de ambas as pontas, quando aprovado para o ambiente. Verifique o grupo negociado em cada trecho. Registre a autenticação por certificado separadamente da troca de chaves. |
| Assinaturas | Avalie ML-DSA ou SLH-DSA quando o formato, o protocolo e todos os verificadores tiverem suporte. Use perfis documentados, incluindo regras de validação em transições com mais de uma assinatura. |
| Dados armazenados | Use criptografia autenticada e gestão de chaves. Avalie separadamente os mecanismos assimétricos que protegem as chaves de dados, inclusive em backups. Use mecanismos pós-quânticos apenas em perfis suportados. |

ML-KEM é um mecanismo de encapsulamento de chaves. ML-DSA e SLH-DSA são algoritmos de assinatura. Consulte as versões vigentes dos padrões e a documentação do fornecedor. Use bibliotecas mantidas, configurações suportadas e protocolos publicados. Evite primitivas próprias e combinações improvisadas.

## 4. Verificar a entrega e a migração

- Teste localmente autenticação, autorização e isolamento entre tenants. Para webhooks, verifique rejeição de mensagens alteradas, expiradas ou repetidas. Teste rotação com chaves novas e antigas conforme a política.
- Em homologação, verifique negociação TLS por trecho, algoritmos efetivamente em uso, interoperabilidade com clientes e impacto de desempenho. Registre o que ficou sem verificação por falta de acesso ou suporte.
- Se precisar manter compatibilidade legada, delimite os clientes autorizados, meça uso e falhas de negociação, defina prazo e critérios para encerrar a exceção e registre a estratégia de reversão. Se o perfil for obrigatório, trate negociação incompatível como falha.
- Entregue as mudanças e um resumo com controles implementados, cobertura pós-quântica por trecho ou componente, testes executados e pendências, reportando achados no esquema mínimo `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Registre dependências de infraestrutura quando uma mudança no código da API não alcançar o ponto de terminação TLS.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para planejar a migração, inventarie onde há TLS, assinaturas e chaves de longa duração, priorize os dados que precisam permanecer confidenciais por anos e teste o suporte a algoritmos híbridos no ambiente de homologação.

### Referências

- [NIST FIPS 203 — ML-KEM](https://csrc.nist.gov/pubs/fips/203/final)
- [NIST FIPS 204 — ML-DSA](https://csrc.nist.gov/pubs/fips/204/final)
- [NIST FIPS 205 — SLH-DSA](https://csrc.nist.gov/pubs/fips/205/final)
- [OWASP API Security](https://owasp.org/API-Security/)

## Skills relacionadas

- [post-quantum-microservices](../post-quantum-microservices/SKILL.md) para aplicar criptografia pós-quântica entre microsserviços.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
