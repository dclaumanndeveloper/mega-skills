---
name: package-registry-development
description: "Use when building public or private package registry servers with immutable releases, signed publication and organization access controls. Use para criar servidores de registro de pacotes públicos e privados com publicação assinada, busca e isolamento por organização."
---

# Desenvolvimento de registros de pacotes

## Parte 1 — Análise e planejamento

1. Identifique protocolos dos clientes, formato dos pacotes, responsáveis pelos namespaces, tráfego e limites. Especifique contratos de metadados, download, busca, publicação e retirada.
2. Modele organizações, publicadores, leitores, versões imutáveis e eventos de auditoria. Vincule tokens e chaves de assinatura confiáveis a cada organização. Defina rotação, revogação e verificação histórica.
3. Escolha armazenamento local ou S3. Planeje resumos de conteúdo, transações de metadados, limpeza de objetos órfãos e recuperação de envios interrompidos.
4. Defina metas de disponibilidade, atraso de replicação e recuperação. Separe chaves de cache por organização, visibilidade e versão. Proteja metadados privados de caches compartilhados.

Em **modo somente leitura**, preserve registros e credenciais e grave apenas relatórios. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e testes

1. Exija TLS, privilégios mínimos, limites de requisição e isolamento entre organizações. Autorize cada rota antes de consultar metadados. Mantenha credenciais fora de URLs, logs e erros.
2. Valide nomes, versões, dependências, resumo e assinatura do publicador. Armazene conteúdo imutável, exija unicidade por organização, nome e versão e grave publicação e auditoria na mesma transação.
3. Implemente busca indexada e downloads restritos às organizações autorizadas. Confira os dados antes de servi-los. Invalide o cache após a confirmação da transação e replique apenas versões completas.
4. Teste publicações simultâneas, duplicidade, adulteração, acesso entre organizações e gravações negadas. Use o cliente de destino para instalar, atualizar e restaurar offline. Teste contingência e restauração de backups quando disponíveis.
5. Entregue um plano de implantação com credenciais de produção separadas, monitoramento e reversão. Não exponha o exemplo local à internet.

## Referência executável

Instale as skills de gerenciador de pacotes, compilação incremental e compilador. Em `scripts/` com Python 3.12 e OpenSSL 3, rode `python -m pip install -r requirements.txt` e `python -B test_registry.py`. O teste cria certificados TLS, chaves, políticas e banco SQLite temporários.
Execute `python registry.py db.sqlite policies.json cert.pem key.pem` em 127.0.0.1:8443. Associe cada organização a public (booleano), reader e writer (resumos SHA-256 hexadecimais de tokens aleatórios distintos) e key (chave pública Ed25519 bruta em hexadecimal).
Envie POST /ORG/packages com token Bearer de escrita e X-Signature contendo a assinatura Ed25519 em hexadecimal de canonical(doc). O JSON contém org, name, version, source e deps. GET /ORG/index retorna o índice com os códigos-fonte. GET /ORG/search/PREFIX filtra nomes.
O exemplo de nó único limita envios a 16 KiB e índices a 1 MiB. Usa uma chave por organização, desativa cache HTTP e não inclui replicação nem adaptador S3.

## Entrega

Entregue contrato da API, políticas de armazenamento e acesso, evidências de auditoria, testes de integração e limites. Em revisão ou auditoria completa, gere relatórios técnicos em `.md` e `.pdf` seguindo project-review-router. Em instalação parcial, instale as três dependências ou adapte a interface do cliente. Renderize o Markdown em PDF com resumo, evidências, severidade, ações e limites.

### Exemplo

Publique base 1.0.0 e answer 1.0.0 em uma organização privada. Instale answer, publique base 1.1.0 e atualize. Confira a mudança de 40 para 42 e o retorno HTTP 409 para publicação duplicada.

## Skills relacionadas

- [package-manager-development](../package-manager-development/SKILL.md)
- [release-versioning-and-publishing](../release-versioning-and-publishing/SKILL.md)
- [sbom-and-artifact-provenance](../sbom-and-artifact-provenance/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
