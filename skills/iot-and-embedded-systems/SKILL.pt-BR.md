---
name: iot-and-embedded-systems
description: "Use when designing, building, or reviewing IoT devices and embedded software: firmware structure, connectivity (MQTT), power and memory limits, secure boot and updates, device identity, and fleet operations. Use para projetar, construir ou revisar dispositivos IoT e software embarcado: estrutura do firmware, conectividade (MQTT), limites de energia e memória, boot seguro e atualizações, identidade do dispositivo e operação de frotas."
---

# IoT e sistemas embarcados

Esta skill trata de **dispositivos e firmware** e da sua conexão com a nuvem. Chaves e certificados ficam em `../cryptographic-key-lifecycle/SKILL.md` e `../tls-certificate-and-pki-management/SKILL.md`, ingestão de dados em `../time-series-data-modeling/SKILL.md`, mensageria em `../rabbitmq-implementation/SKILL.md` e `../kafka-stream-processing/SKILL.md`, observabilidade em `../microservices-observability/SKILL.md`, revisão de segurança em `../cybersecurity-review/SKILL.md` e rede local em `../home-and-office-network-optimization/SKILL.md`.

## Parte 1 — Leitura e diagnóstico

1. Defina o produto e as restrições: microcontrolador ou placa (por exemplo, ESP32, STM32, Raspberry Pi), sistema operacional ou RTOS, memória, energia (bateria ou rede elétrica), conectividade (Wi-Fi, BLE, LoRa, celular), ambiente e vida útil esperada.
2. Revise a estrutura do firmware: separação entre hardware e lógica (camada de abstração), tratamento de interrupções, uso de memória (sem alocação dinâmica imprevisível), tarefas e prioridades, watchdog e recuperação de falhas, e testabilidade fora do hardware.
3. Revise a conectividade: protocolo (MQTT, CoAP, HTTP), qualidade de serviço, reconexão com espera progressiva, buffer de dados sem rede, sincronização de relógio e consumo de energia e de dados.
4. Revise a segurança: identidade única por dispositivo (certificado ou chave em elemento seguro, nunca credencial comum a toda a frota), boot seguro, atualização assinada com reversão, interfaces de depuração desativadas em produção, comunicação criptografada e minimização dos dados coletados.
5. Revise a operação da frota: provisionamento, atualização remota gradual (OTA), telemetria de saúde, revogação de dispositivos comprometidos, fim de vida e privacidade de dados do usuário.

Em **modo somente leitura**, entregue os achados, no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem gravar firmware nem acessar dispositivos.

## Parte 2 — Implementação e validação

1. Estruture o firmware em camadas, com a lógica testável no computador (testes unitários com simuladores ou stubs de hardware) e o hardware isolado em drivers finos. Habilite o watchdog e trate todas as falhas de comunicação.
2. Configure identidade e segurança desde o início: credenciais por dispositivo provisionadas na fabricação, boot seguro, atualizações assinadas e verificação de integridade antes de aplicar, com partição de reversão.
3. Meça o consumo de energia e o uso de memória e de CPU no hardware real, e valide o comportamento em condições adversas: queda de energia no meio de uma atualização, rede instável, temperatura e reinícios repetidos.
4. Implemente a atualização remota de forma gradual (percentual da frota, janela, parada automática em falha) e a telemetria de saúde, e teste a revogação de um dispositivo.
5. Documente o hardware, o processo de gravação, a segurança e o plano de fim de vida e registre o que não foi testado em dispositivos reais.

## Entrega

Entregue a arquitetura, o firmware ou os achados, os testes (em simulação e no hardware), as medições de energia e memória, o plano de atualização e segurança da frota e o que não foi verificado.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Em um sensor a bateria que reinicia ao perder a conexão MQTT, adicione reconexão com espera progressiva, buffer local dos últimos valores, watchdog e teste, no hardware, uma queda de energia durante uma atualização OTA com reversão automática.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
