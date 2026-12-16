---
name: digital-cinema-mastering-and-dcp
description: "Use when mastering or verifying a Digital Cinema Package (DCP) for theatrical projection or festival delivery. Use para masterizar e validar pacotes DCP para salas de cinema e festivais, com imagem XYZ, áudio multicanal, legendas e verificação de integridade."
---

# Masterização para cinema digital e entrega DCP

Para entregar filmes e séries em pacotes IMF a distribuidoras de streaming, use [imf-mastering-and-streaming-delivery](../imf-mastering-and-streaming-delivery/SKILL.md).

## Parte 1 — Análise e planejamento

1. Obtenha a ficha técnica da sala ou do festival. Registre perfil SMPTE ou Interop, resolução, taxa de quadros aceita, limite de dados, idiomas, criptografia e meio de entrega. Marque requisitos desconhecidos como pendentes antes de fechar a versão.
2. Inspecione o máster com ffprobe e decodifique trechos com FFmpeg. Confira duração, cadência, proporção, níveis, primárias, curva de transferência e canais contra a documentação da finalização. Resolva divergências antes de converter cor ou velocidade.
3. Escolha Flat (1998×1080 ou 3996×2160) ou Scope (2048×858 ou 4096×1716) em 2K ou 4K. Preserve o enquadramento com barras quando necessário. Para mudança de cadência, calcule o impacto na duração e ajuste áudio e legendas juntos.
4. Mapeie cada composição por idioma, versão, rolos, mixagem estéreo, 5.1 ou 7.1 e legendas. Decida entre uma versão original autônoma (OV) e uma versão complementar (VF) que reutiliza arquivos de uma OV identificada e disponível.

Em **modo somente leitura**, registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Grave apenas os relatórios fora do pacote. Preserve o máster e o DCP recebido.

## Parte 2 — Masterização e validação

1. Em cópia de trabalho, configure a transformação do espaço de origem para XYZ de cinema digital uma única vez, no DaVinci Resolve ou no DCP-o-matic. Compare pretos, altas luzes e tons de pele com a referência usando exibição calibrada e transformação de visualização adequada.
2. Prepare PCM de 24 bits a 48 ou 96 kHz conforme o perfil. Confira o destino de cada canal com identificação individual, incluindo central, LFE e surrounds. Preserve a mixagem aprovada. Teste fontes, acentos, quebras, margens e tempos de legenda por idioma e rolo.
3. No DCP-o-matic, selecione o perfil e limite de dados acordados, codifique imagem JPEG 2000 e empacote imagem e áudio em arquivos MXF separados. Gere as legendas no formato do perfil, a lista de composição (CPL), a lista de arquivos (PKL), ASSETMAP e VOLINDEX.
4. Se houver criptografia, confirme certificado do servidor, fuso horário e janela das sessões antes de gerar a KDM. Mantenha chaves privadas fora do pacote e do relatório. Sem ferramenta de autoria compatível, entregue o plano e registre a geração pendente.
5. Execute o verificador do DCP-o-matic na cópia de entrega. Confira caminhos, UUIDs, tamanhos, hashes da PKL, referências da CPL e durações por rolo. Verifique a VF junto da OV correta. Bloqueie a entrega por arquivo ausente, hash inválido ou erro de perfil. Regenere e valide novamente.
6. Reproduza cada composição em leitor de DCP. Confira sincronismo no início, nas trocas de rolo e no fim, canais, cor, enquadramento e legendas. Registre separadamente a ingestão e o teste de projeção na sala, indicando quando não foram realizados.

## Entrega

Entregue o pacote solicitado com a estrutura intacta e, em pasta separada, o relatório técnico em `.md` e `.pdf`, inclusive em revisão ou auditoria completa. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown em PDF com resumo, requisitos, IDs de CPL, dependências, evidências, severidade, ações e limites. Confira os dois arquivos e informe falhas de geração.

### Exemplo

Um festival pede uma versão legendada e não possui a OV. Prepare um pacote autônomo com imagem, som e legendas e valide a reprodução sem acesso ao projeto de origem.

## Skills relacionadas

- [video-quality-control-and-export](../video-quality-control-and-export/SKILL.md)
- [professional-video-editing](../professional-video-editing/SKILL.md)
- [audio-cleanup-and-mixing](../audio-cleanup-and-mixing/SKILL.md)
- [video-localization-and-dubbing](../video-localization-and-dubbing/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
