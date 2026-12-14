---
name: grpc-and-protobuf-development
description: "Use when building gRPC services and clients with Protocol Buffers, generating stubs from .proto files, handling unary RPCs or bidirectional streams, deadlines and cancellation. Use para desenvolver microsserviços gRPC com Protobuf, gerar clientes e servidores, implementar streaming e propagar prazos e cancelamentos."
---

# Desenvolvimento com gRPC e Protocol Buffers

## Parte 1 — Leitura e planejamento

1. Levante definições de serviços, pacotes, consumidores, código gerado, versões dos runtimes e comandos de build. Confira suporte a HTTP/2 e tempos limite nos proxies e balanceadores usados pelo projeto.
2. Escolha chamadas unárias ou streaming do servidor, do cliente ou bidirecional conforme a direção e a duração das mensagens. Defina ordem em cada direção, limites de requisição e resposta, cancelamento, condições de reenvio e critérios de conclusão.
3. Identifique os limites de confiança, a identidade exigida, as permissões por método e recurso e os metadados permitidos. Em modo somente leitura, entregue a matriz de RPCs e os achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada` e encerre antes de regenerar código.

## Parte 2 — Implementação e validação

1. Defina mensagens no pacote versionado do projeto. Use números de campo estáveis, presença explícita quando a ausência diferir do valor padrão e valor zero para estado não especificado em novos enums proto3. Reserve nomes e números removidos. Para contratos publicados use [Compatibilidade de contratos de API](../api-contract-compatibility/SKILL.md).
2. Fixe versões do compilador e dos plugins de linguagem, regenere pelo build do projeto ou pelo Buf e compile clientes e servidores gerados. Implemente os métodos pelas interfaces geradas. Reutilize canais e configure credenciais de transporte, interceptadores de autenticação e autorização por recurso.
3. Defina prazos no cliente e propague o tempo restante e o cancelamento aos serviços chamados. Converta erros de domínio em códigos de status gRPC com detalhes sanitizados. Limite tempo e tentativas e exija idempotência ou deduplicação para escritas sujeitas a reenvio. Reconcilie resultados incertos após um timeout.
4. Limite filas e tamanhos das mensagens. Respeite o controle de fluxo, permita leitura e escrita independentes em chamadas bidirecionais e trate encerramento de apenas uma direção, desconexão e desligamento gradual. Defina retomada e tratamento de duplicatas na reconexão.
5. Teste os clientes gerados com um servidor real de teste pelo transporte previsto. Cubra chamadas válidas, entradas inválidas, acesso negado, prazos expirados, cancelamento, leitores lentos, fluxos interrompidos e liberação de recursos. Confira o status final, os metadados finais e o conteúdo das mensagens.

## Entregáveis

Entregue definições, comandos de geração, alterações de cliente e servidor, evidências de teste e pendências por runtime. Em instalação parcial compare com os descritores publicados e teste versões distintas de clientes e servidores.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para acompanhar pedidos por streaming do servidor, autorize o acesso ao pedido antes da assinatura. Envie eventos numerados por uma fila limitada. Cancele pelo cliente lento e verifique a liberação da assinatura. Reconecte a partir da última sequência confirmada e confira se o cliente aplica cada atualização uma única vez.
