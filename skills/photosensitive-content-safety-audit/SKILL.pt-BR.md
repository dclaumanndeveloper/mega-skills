---
name: photosensitive-content-safety-audit
description: "Use when screening audiovisual content for photosensitive seizure risks, analyzing general or red flashes, mitigating strobe effects and retesting exports. Use para auditar fotossensibilidade em vídeos e animações, detectar flashes, padrões visuais e efeitos estroboscópicos, corrigir e revalidar as saídas."
---

# Auditoria de fotossensibilidade em conteúdo audiovisual

## Parte 1 — Análise e planejamento

1. Preserve o original e identifique versão, duração, resolução, cadência, timestamps, espaço de cor, SDR ou HDR, dispositivos e condições de exibição. Registre tamanho aparente, distância, campo visual, repetição e combinações de camadas.
2. Defina o escopo com as [WCAG 2.2](https://www.w3.org/TR/WCAG22/#seizures-and-physical-reactions) quando aplicáveis. Para TV, jogos, realidade virtual e painéis de LED, confirme também os requisitos específicos do destino e os limites do método. Uma captura não mede a cintilação física da tela.
3. Desative a reprodução automática. Use ffprobe para inspecionar o fluxo e FFmpeg para decodificar todos os quadros em ordem de apresentação, preservando tempos variáveis. Examine métricas por região sem exibir sequências suspeitas. Médias globais, cortes de cena e amostras espaçadas podem ocultar flashes.
4. Use analisador especializado compatível com o perfil de cor. Avalie pares de transições opostas, luminância relativa, vermelho saturado e área simultânea em janelas móveis de um segundo. Inclua emendas, retorno do fim ao início e sobreposições. Registre ferramenta, versão, parâmetros e cobertura.
5. Para o critério 2.3.1 (A), confira os limites de três flashes gerais e três vermelhos em qualquer segundo ou a exceção de área prevista na definição normativa. Calcule a área no campo visual de 10° conforme a norma. Para 2.3.2 (AAA), não admita mais de três flashes em qualquer segundo, sem exceção de área. Sem dados ou ferramenta adequados, registre resultado inconclusivo.
6. Registre separadamente listras contrastantes, inversões repetidas, oscilações de brilho e movimento intenso. Não atribua falha de um critério de flashes apenas pela presença desses padrões. Localize cada achado por ID, intervalo, região, medição, critério e severidade.

Em **modo somente leitura**, preserve mídias e configurações. Grave apenas relatórios com `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Em cópia versionada, remova pulsos, reduza alternâncias de luminância ou vermelho saturado, substitua cortes repetidos por transições graduais e simplifique padrões. Prefira corrigir a camada de origem. Documente cada ajuste e preserve legibilidade, significado e sincronismo.
2. Teste em cópia o filtro `photosensitivity` do FFmpeg se disponível e compatível. Confira artefatos, cor e duração. Trate a filtragem como mitigação sujeita a nova medição. Avisos e controles de pausa não corrigem uma sequência que excede os limites.
3. Ofereça versão com movimento reduzido e alternativa estática quando pertinente. Em interfaces, respeite `prefers-reduced-motion` e teste também o modo padrão. Em jogos e transmissões, ensaie combinações críticas e prepare uma cena de reserva sem flashes.
4. Repita a análise integral após composição, redimensionamento, conversão de cadência, mapeamento de tons e compressão em cada saída entregue. Compare medições por ID, procure novos intervalos e registre trechos e cenários não avaliados. Evite expor pessoas fotossensíveis para testar o conteúdo.

## Entrega

Entregue as cópias corrigidas solicitadas e o histórico de alterações. Em auditoria ou revisão, gere relatório técnico em `.md` e `.pdf` conforme project-review-router, com evidências estáticas, resultados antes e depois quando disponíveis e limites por saída. Nunca garanta ausência de risco.
Em instalação parcial, renderize o Markdown em PDF com resumo, severidades, evidências, ações e limites. Confira os dois arquivos e informe falhas de geração.

### Exemplo

Se a última cena e a primeira passarem isoladamente, teste também a janela de um segundo que atravessa a emenda da reprodução em ciclo.

## Skills relacionadas

- [video-quality-control-and-export](../video-quality-control-and-export/SKILL.md)
- [motion-graphics-and-animated-infographics](../motion-graphics-and-animated-infographics/SKILL.md)
- [video-restoration-and-upscaling](../video-restoration-and-upscaling/SKILL.md)
- [accessibility-audit-and-remediation](../accessibility-audit-and-remediation/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
