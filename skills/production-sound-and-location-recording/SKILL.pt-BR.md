---
name: production-sound-and-location-recording
description: "Use when recording production sound on location, choosing boom and lavalier microphones, routing isolated dialogue tracks and monitoring takes. Use para captar som direto em locação, avaliar acústica, configurar boom, lapelas e gravadores multicanal e identificar falas que exigem regravação."
---

# Som direto e gravação em locação

Para substituir falas comprometidas no idioma original em sessão de estúdio, use [automated-dialogue-replacement](../automated-dialogue-replacement/SKILL.md).

## Parte 1 — Análise e planejamento

1. Leia roteiro e plano de filmagem. Identifique falas simultâneas, deslocamentos, enquadramentos, mudanças de intensidade e sons ambientes necessários. Confirme autorização para gravar, formatos de entrega e quem opera os equipamentos.
2. Escute a locação nos horários previstos. Compare fala e silêncio em cada posição. Registre reverberação, vento, tráfego, climatização, ruído elétrico e interferências sem fio. Teste mudanças de posição, proteção contra vento e materiais absorventes. Sem acesso, indique o que precisa ser medido no local.
3. Escolha o padrão direcional do microfone de boom conforme reflexões e ruído lateral. Planeje a trajetória fora do quadro e das sombras. Reserve lapelas para planos abertos ou deslocamentos e confira atrito da roupa e estabilidade do sinal durante o ensaio.
4. Monte a ficha `cena | pessoa ou fonte | microfone | entrada | faixa isolada | saída de referência | reserva`. Verifique canais disponíveis, alimentação, autonomia, espaço de gravação, compatibilidade de timecode e alternativa para falha do gravador principal.

Em **modo somente leitura**, grave apenas relatórios. Não altere configurações ou inicie gravações. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Captação e validação

1. Configure equipamentos por interface autorizada e compatível ou forneça instruções ao operador. Confira entradas de microfone ou linha e alimentação exigida por cada modelo. Use a especificação da produção ou, como ponto de partida para vídeo, BWF PCM a 48 kHz e 24 bits.
2. Nomeie e arme faixas isoladas antes dos faders e uma mixagem guia separada. Teste a fala mais intensa com fones e medidores, deixando margem para picos. Confira saturação no transmissor, receptor e pré-amplificador. Uma faixa de segurança com ganho menor só protege contra sobrecarga posterior ao ponto de divisão.
3. Se disponível, grave em equipamento independente e reproduza um teste de ambas as gravações. Defina relógio mestre, taxa de quadros e convenção drop-frame. Sincronize os dispositivos compatíveis e confira o desvio após reinícios e no fim de tomadas longas. Use claquete visível e audível como referência adicional.
4. Antes de cada tomada, confirme a gravação efetiva e identifique cena e tomada. Monitore cada canal quanto a cortes, distorção, atrito e ruído de manuseio. Capture som de sala com a mesma configuração e grave ambientes e falas avulsas em arquivos identificados.
5. Reproduza os trechos suspeitos e compare boom, lapelas e reserva. Registre arquivo, canal, intervalo, fala afetada e alternativa utilizável. Se a fala estiver comprometida em todas as fontes, indique a frase exata para repetir enquanto a equipe ainda estiver na locação.
6. Confira duração, canais, taxa de amostragem e timecode nos arquivos fechados. Preserve as faixas originais e entregue ao responsável pelas mídias o mapa de canais, desvios e ocorrências. Diferencie testes realizados de ajustes propostos e pendências do operador.

## Entrega

Entregue o boletim de som em XLSX com abas de canais, tomadas e ocorrências e o relatório técnico em `.md` e `.pdf`, inclusive em revisão ou auditoria completa. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown em PDF com resumo, evidências, severidade, ações e limites. Confira os arquivos e os vínculos entre tomadas e canais. Informe falhas de geração.

### Exemplo

A lapela falha durante uma resposta. Confira a mesma frase no boom. Se estiver inteligível e sem distorção, identifique a faixa e o intervalo para a montagem e teste a lapela antes da próxima tomada.

## Skills relacionadas

- [video-shooting-and-cinematography](../video-shooting-and-cinematography/SKILL.md)
- [audio-cleanup-and-mixing](../audio-cleanup-and-mixing/SKILL.md)
- [on-set-media-management-and-dailies](../on-set-media-management-and-dailies/SKILL.md)
- [sound-design-and-original-scoring](../sound-design-and-original-scoring/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
