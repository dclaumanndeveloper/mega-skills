---
name: accessible-emergency-alert-production
description: "Use when preparing accessible multilingual public warnings, validating Common Alerting Protocol (CAP) messages or testing emergency alert updates and cancellations across channels. Use para produzir alertas de emergência acessíveis e multilíngues, validar mensagens CAP e ensaiar atualizações e cancelamentos em múltiplos canais."
---

# Produção de alertas de emergência acessíveis

## Parte 1 — Análise e planejamento

1. Identifique autoridade emissora, jurisdição, responsável pela aprovação e perfil CAP adotado. Confira o boletim oficial vigente em canal autenticado. Registre fonte, versão, data, hora e fuso. Se houver conflito, preserve o rascunho e encaminhe a dúvida ao responsável.
2. Extraia perigo, urgência, severidade, certeza, área, público, vigência e ação de proteção. Preserve as distinções da classificação oficial. Não invente rotas, abrigos, prazos ou instruções. Marque dados ausentes e impeça a liberação de conteúdo crítico não confirmado.
3. Mapeie `público | idioma | necessidade de acesso | canal | limite | alternativa | responsável`. Planeje SMS, aplicativos, painéis e sistemas compatíveis. Preveja alternativas independentes de internet, visão ou audição. Verifique limites de caracteres, cobertura e disponibilidade.
4. Separe ambientes, credenciais e destinos. Use dados fictícios e receptores simulados sem acesso à produção. Identifique todas as versões de ensaio como teste, inclusive áudio e imagens. Não use listas reais de destinatários.

Em **modo somente leitura**, preserve configurações e mensagens. Grave apenas relatórios com `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Escreva em linguagem simples quem deve agir, onde, quando e como, com identificação do perigo e da fonte. Preserve a ação essencial sem depender de links. Confira traduções, negações, datas, unidades e topônimos com revisores fluentes.
2. Prepare texto acessível, áudio com voz autorizada, pictogramas acompanhados de texto e vídeo em Libras quando pertinente, com revisão por profissionais qualificados e pessoas surdas fluentes. Confira equivalência com a versão oficial e registre formatos pendentes. Evite flashes e instruções transmitidas apenas por cor.
3. Gere XML conforme [CAP 1.2](https://docs.oasis-open.org/emergency/cap/v1.2/CAP-v1.2-os.html) e perfil local. Defina identificador único, emissor, instante com fuso, estado, tipo e escopo. Use `status=Test` em testes técnicos. Para o alerta multilíngue, separe blocos `info` por idioma e confira urgência, severidade, certeza, vigência e área. Valide esquema, regras locais e correspondência entre descrição geográfica e coordenadas.
4. Implemente adaptadores em ambiente isolado. Verifique segmentação de SMS, truncamento em notificações, tempo de leitura em painéis e anúncios por leitor de tela. Teste falha do canal principal e compare o conteúdo recebido com o aprovado. Diferencie aceitação pelo provedor de entrega confirmada.
5. Para `Update` e `Cancel`, gere novo identificador e indique em `references` as mensagens afetadas por `sender,identifier,sent`. Simule duplicatas, atraso, inversão de ordem e expiração. Bloqueie reenvios obsoletos, atualize canais persistentes e prepare correção explícita para mensagens já entregues. Não interprete expiração como fim do perigo.
6. Exija aprovação humana explícita da autoridade responsável antes de qualquer disparo real, inclusive atualização ou cancelamento. Vincule a aprovação à versão exata, área, destinos, canais e vigência. Invalide-a após alterações. Uma aprovação de teste não autoriza produção.

## Entrega

Entregue rascunhos por idioma e canal, XML CAP, matriz de cobertura, resultados dos testes, pendências e registro de aprovação sem segredos nem dados pessoais desnecessários. Identifique o que foi apenas simulado.
Em revisão ou auditoria completa, gere relatório técnico em `.md` e `.pdf` conforme project-review-router. Se indisponível, renderize o Markdown em PDF com resumo, evidências, severidade, ações e limites. Confira ambos os arquivos.

### Exemplo

Se uma cópia atrasada do alerta chegar após o cancelamento, confirme no simulador que o painel permanece atualizado e que a fila não gera outro SMS.

## Skills relacionadas

- [crisis-communication-and-reputation-management](../crisis-communication-and-reputation-management/SKILL.md)
- [transactional-notifications-and-delivery](../transactional-notifications-and-delivery/SKILL.md)
- [plain-language-and-easy-read-production](../plain-language-and-easy-read-production/SKILL.md)
- [sign-language-video-production](../sign-language-video-production/SKILL.md)
- [augmentative-and-alternative-communication](../augmentative-and-alternative-communication/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
