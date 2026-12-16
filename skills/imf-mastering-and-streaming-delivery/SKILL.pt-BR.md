---
name: imf-mastering-and-streaming-delivery
description: "Use when authoring or validating Interoperable Master Format (IMF) packages, supplemental deliveries and episode versions for streaming distributors under SMPTE ST 2067. Use para masterizar e validar pacotes IMF completos ou suplementares de filmes e séries para plataformas de streaming, com versões por idioma e território."
---

# Masterização IMF para plataformas de streaming

Para distribuir vídeos gravados com qualidade adaptativa em HLS ou MPEG-DASH, use [adaptive-video-streaming-and-vod](../adaptive-video-streaming-and-vod/SKILL.md).

## Parte 1 — Análise e planejamento

1. Obtenha a especificação do destinatário e registre revisão, aplicação da família SMPTE ST 2067 (como App #2E), restrições adicionais e forma de entrega. Sem a ficha vigente, limite o parecer aos requisitos conhecidos e liste as decisões pendentes.
2. Monte a matriz `título | episódio | corte | território | idioma | imagem | áudio | legendas | composição base`. Identifique o máster aprovado de cada versão. Compare os tempos de início, créditos, duração e pontos de corte antes de compartilhar faixas.
3. Confira resolução, compressão, profundidade de bits, taxa de quadros racional e colorimetria. Para SDR, HDR10 e Dolby Vision, confronte a curva de transferência e os metadados exigidos com a versão aprovada. Verifique o alinhamento dos metadados dinâmicos após remontagens.
4. Confira idioma, função, canais, frequência de amostragem e loudness de cada mixagem estéreo, surround ou Dolby Atmos. Identifique dublagem, audiodescrição, legendas completas e forçadas. Registre formatos que exigem ferramentas especializadas ou licenças indisponíveis.
5. Escolha pacote completo ou suplementar. Para o suplemento, confirme que o destinatário possui a base exata e aceita referências externas. Inventarie os arquivos reutilizáveis por UUID e hash. Se a base for incerta, planeje uma entrega autônoma.

Em **modo somente leitura**, preserve as fontes e grave apenas os relatórios fora do pacote. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Autoria e validação

1. Em diretório separado, use uma ferramenta de autoria compatível com a aplicação escolhida. Gere arquivos de faixa MXF conforme o perfil e associe os descritores e idiomas corretos. Preserve os arquivos inalterados e atribua novos identificadores aos recursos modificados.
2. Crie uma lista de reprodução (CPL) por composição. Monte as faixas virtuais por segmento e confira pontos de entrada, durações e repetições na taxa de cada recurso. Converta para uma base de tempo comum antes de comparar imagem, som e texto.
3. Gere a lista de arquivos (PKL) e o ASSETMAP. Verifique UUIDs, caminhos, tamanhos e hashes dos itens entregues. Resolva todas as referências da CPL usando o pacote e as bases declaradas. Bloqueie a entrega se faltar um recurso ou houver divergência de integridade.
4. Execute um validador IMF compatível, como Photon para as verificações suportadas. Registre versão, regras cobertas e erros por composição. Aplique também as exigências da plataforma. Após correções, regenere os documentos afetados e repita os testes.
5. Reproduza cada composição resolvida em leitor compatível. Confira sincronismo no início, nas emendas e no fim, além de cores, idiomas, canais e alinhamento das legendas. Se faltar suporte para uma faixa, marque a verificação como pendente.
6. Separe os resultados da validação local, da transferência autorizada e do aceite pelo destinatário. Exija evidência do portal para declarar aceite. Sem ferramenta de autoria, entregue o plano e identifique os pacotes que ainda precisam ser gerados.

## Entrega

Entregue o pacote solicitado e, fora dele, a matriz de versões e o relatório técnico em `.md` e `.pdf`, inclusive em revisão ou auditoria completa. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown em PDF com resumo, IDs de CPL, dependências, evidências, severidade, ações e limites. Verifique os dois arquivos e informe falhas de geração.

### Exemplo

Uma distribuidora solicita a troca da dublagem de um episódio. Com a base confirmada, gere a nova faixa e uma nova CPL que reutilize a imagem aprovada. Valide o suplemento junto da base e confira a sincronia após os créditos iniciais.

## Skills relacionadas

- [digital-cinema-mastering-and-dcp](../digital-cinema-mastering-and-dcp/SKILL.md)
- [video-quality-control-and-export](../video-quality-control-and-export/SKILL.md)
- [video-localization-and-dubbing](../video-localization-and-dubbing/SKILL.md)
- [audio-cleanup-and-mixing](../audio-cleanup-and-mixing/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
