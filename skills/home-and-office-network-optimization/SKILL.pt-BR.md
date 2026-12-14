---
name: home-and-office-network-optimization
description: "Use when diagnosing or improving a home or small-office internet connection through the router: slow speeds, latency, jitter, packet loss, Wi-Fi coverage, channel congestion, DNS, or QoS. Use para diagnosticar e melhorar a internet de casa ou escritório pelo roteador: lentidão, latência, jitter, perda de pacotes, cobertura Wi-Fi, canais congestionados, DNS e QoS."
---

# Otimização de rede doméstica e de pequeno escritório

Esta skill trata da **rede local e do acesso à internet** (roteador, Wi-Fi, cabos, DNS do cliente). Desempenho da máquina fica em `../cross-platform-performance/SKILL.md` e `../windows-resource-management/SKILL.md`, segmentação de nuvem em `../cloud-network-segmentation/SKILL.md`, domínios e zonas DNS em `../dns-and-domain-security/SKILL.md`. Não é possível medir nem alterar o roteador do usuário a partir de um ambiente remoto: oriente os testes e interprete os resultados que o usuário trouxer.

## Parte 1 — Leitura e diagnóstico

1. Defina o sintoma e a meta: lentidão geral, queda em chamadas de vídeo, jogos com lag, sinal fraco em um cômodo ou queda intermitente. Registre o plano contratado, o equipamento (modem, roteador, repetidores), os dispositivos afetados e os horários.
2. Isole a camada, do mais simples ao mais complexo: teste por cabo direto no roteador, depois por Wi-Fi perto e longe dele, e compare com o plano contratado. Meça velocidade, latência, jitter e perda de pacotes (por exemplo, `ping` e `traceroute` ao roteador e a um destino externo) em mais de um horário. Se o problema já aparece por cabo, a causa é o provedor, o modem ou o roteador, não o Wi-Fi.
3. Para Wi-Fi, verifique banda (2,4 e 5 GHz), canal e largura, redes vizinhas concorrentes, potência de sinal por cômodo, posição do roteador, obstáculos e dispositivos antigos que reduzem a taxa de todos. Para DNS, compare o tempo de resposta do resolvedor atual com alternativas.
4. Avalie a segurança básica antes de mexer: firmware desatualizado, senha administrativa padrão, WPS ligado, gestão remota exposta e criptografia fraca (prefira WPA2/WPA3).

Em **modo somente leitura**, entregue o diagnóstico e o plano de ajustes, no formato `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`, sem pedir alterações.

## Parte 2 — Implementação e validação

1. Registre a configuração atual (prints ou backup do roteador) antes de qualquer mudança, para poder reverter.
2. Altere uma variável por vez, com ganho esperado claro: reposicionar o roteador (alto, central, longe de metal e micro-ondas), escolher canal menos congestionado, separar ou combinar bandas, atualizar firmware, trocar cabos ruins, ligar dispositivos fixos por cabo e, se a cobertura exigir, usar mesh ou pontos de acesso com backhaul por cabo em vez de repetidores simples.
3. Ajuste DNS e QoS só quando a medição indicar benefício: troque o resolvedor com atenção à privacidade e priorize chamadas e trabalho sobre downloads em picos de uso. Evite "otimizadores" e firmware não oficial sem necessidade.
4. Meça de novo nas mesmas condições e compare antes e depois, com variação entre execuções. Descarte ajustes dentro do ruído e reverta os que não ajudaram.
5. Se a medição por cabo ficar abaixo do plano contratado, reúna as evidências (horários, testes, resultados) e acione o provedor, em vez de continuar ajustando a rede local.

## Entrega

Entregue a linha de base, a camada do problema, as mudanças aplicadas ou recomendadas, as medições antes e depois, como reverter e o que ficou sem medir.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para um Wi-Fi lento na sala de estar: o teste por cabo atinge o plano, o 5 GHz fica fraco por causa de uma parede e o canal 2,4 GHz está saturado pelos vizinhos. Mova o roteador para um ponto central, mude o canal, confirme o ganho de velocidade e de latência na sala e registre a configuração anterior para reversão.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
