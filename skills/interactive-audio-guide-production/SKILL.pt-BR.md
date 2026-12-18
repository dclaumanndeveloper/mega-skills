---
name: interactive-audio-guide-production
description: "Use when producing interactive audio guides for museums, exhibitions or walking tours with location-based narration, QR codes and offline playback. Use para criar audioguias de museus, exposições e visitas guiadas com narração por parada, QR Code, geolocalização e reprodução offline."
---

# Produção de audioguias interativos

Para planejar a sinalização acessível de um espaço físico e verificar a continuidade das rotas, use [accessible-wayfinding-and-signage](../accessible-wayfinding-and-signage/SKILL.md).

Para digitalizar e catalogar acervos culturais com visualização IIIF, use [digital-collections-and-iiif-publishing](../digital-collections-and-iiif-publishing/SKILL.md).

## Parte 1 — Análise e planejamento

1. Reúna mapa atualizado, inventário de obras, fontes históricas, público, idiomas, dispositivos, conectividade e requisitos de acessibilidade. Confirme permissões de gravação e distribuição.
2. Atribua um ID estável a cada parada. Registre andar, referência visível ou tátil, código impresso, coordenadas quando úteis, próximas paradas e desvios acessíveis. Confirme barreiras e áreas restritas com a equipe local.
3. Planeje percursos curtos e completos. Some tempos de escuta, observação, descanso e deslocamento sem contar duas vezes ações simultâneas. Identifique pontos seguros para parar e ouvir.
4. Vincule afirmações históricas às fontes por parada. Separe fatos, interpretações e tradições orais. Encaminhe dúvidas à curadoria e valide nomes, pronúncias e traduções.

Em **modo somente leitura**, preserve os originais e grave apenas relatórios. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Escreva por parada uma orientação inicial, descrição, narrativa e indicação do próximo ponto. Inclua transcrição por idioma e alternativas a instruções exclusivamente visuais. Cronometre cada versão.
2. Grave ou use síntese licenciada. Para clonar voz, confirme autorização específica para obra, idiomas e distribuição antes de processar amostras. Misture trilha e ambiência espacial sem encobrir a fala. Confira em fones e mono.
3. Gere um manifesto JSON com versão, início de cada rota e paradas com ID, destinos, código, localização opcional e arquivos de áudio e texto por idioma. Rejeite IDs duplicados, destinos inválidos, paradas inacessíveis e arquivos ausentes.
4. Gere QR Codes com links estáveis e código legível. Resolva os IDs no leitor local mesmo sem rede. Ofereça lista e digitação manual sem câmera ou GPS. Inclua controles de pausa, repetição, velocidade e navegação por leitor de tela.
5. Peça permissão para localização, processe no dispositivo e descarte coordenadas após o uso. Sugira a parada após leituras estáveis dentro do raio calibrado. Se houver ambiguidade, peça seleção. Evite disparos repetidos e preserve a faixa em curso.
6. Baixe previamente leitor, manifesto e mídias do idioma escolhido. Confira integridade antes de trocar a versão ativa. Salve localmente rota, parada, idioma e posição para retomada. Permita apagar o progresso.
7. Teste em modo avião após reabrir o leitor, com permissões negadas, download interrompido, troca de idioma e desvio de rota. Percorra o trajeto e confira placas, QR Codes, tempos e acessibilidade. Separe simulações de verificações presenciais pendentes.

## Entrega

Entregue roteiros com fontes, áudios, transcrições, mapa, placas com QR Codes, manifesto, leitor offline e matriz de testes por rota, dispositivo e idioma. Liste arquivos ausentes e limitações. Não publique sem autorização.
Em revisão ou auditoria completa, gere relatório técnico em `.md` e `.pdf` conforme project-review-router. Na ausência dessa skill, renderize o Markdown em PDF com resumo, evidências, severidade, ações e limites. Confira os dois arquivos.

### Exemplo

Em salas sobrepostas com GPS impreciso, permita digitar o código da placa e ouvir a faixa do andar correto sem internet.

## Skills relacionadas

- [audiobook-production-and-mastering](../audiobook-production-and-mastering/SKILL.md)
- [accessible-media-production](../accessible-media-production/SKILL.md)
- [authorized-voice-cloning](../authorized-voice-cloning/SKILL.md)
- [sound-design-and-original-scoring](../sound-design-and-original-scoring/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
