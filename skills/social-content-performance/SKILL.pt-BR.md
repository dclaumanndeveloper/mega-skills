---
name: social-content-performance
description: "Use when analyzing published content performance on demand or producing recurring reports for YouTube, Instagram, Facebook, TikTok, and Kwai (e.g. video retention, reach and engagement reports, which posts or Shorts performed best). Use também para analisar desempenho de conteúdo publicado e gerar relatórios de retenção, alcance e engajamento (p. ex.: retenção de vídeos, relatório de alcance e engajamento, quais posts ou Shorts foram melhores)."
---

# Análise de desempenho de conteúdo

Analise publicações existentes e transforme os resultados em hipóteses testáveis para o próximo conteúdo. Use integrações oficiais autorizadas ou exportações fornecidas pelo usuário.

## 1. Definir escopo e fontes

- Confirme plataformas, contas, publicações, período, fuso e objetivo, como alcance, retenção, engajamento ou conversão. Use os identificadores e links das publicações quando vierem de [social-content-publishing](../social-content-publishing/SKILL.md).
- Para YouTube, Instagram, Facebook, TikTok e Kwai, consulte a integração disponível para a conta e confira o significado das métricas. Quando faltar acesso, aceite um export do painel oficial. Identifique fonte, data de extração, cobertura, atraso de atualização e lacunas. Registre dados ausentes como indisponíveis.
- Separe conteúdo orgânico de campanhas pagas, formatos distintos e publicações de idades diferentes. Para comparar posts recentes, use janelas de igual idade, como as primeiras 48 horas quando disponíveis.

## 2. Medir e interpretar

- Apresente alcance, impressões, visualizações, tempo assistido, retenção, conclusões, cliques e interações conforme o suporte de cada rede. Informe unidade e denominador de taxas calculadas. Preserve definições próprias das plataformas e compare métricas entre redes somente quando forem compatíveis.
- Sempre que houver curva de retenção, identifique timestamps de queda e relacione-os a roteiro, abertura, troca de cena ou chamada à ação. Compare com publicações semelhantes da mesma conta. Considere duração, exposição, origem de tráfego e amostra antes de atribuir causa.
- Separe observações verificadas de hipóteses. Sugira testes pequenos, como mudar a abertura ou a duração. Registre a variável, o resultado esperado, a métrica e a janela de avaliação.

## 3. Executar sob demanda ou agendar

| Modo | Execução |
| --- | --- |
| Sob demanda | Colete os dados do recorte, faça a comparação e entregue o relatório com a cobertura disponível. |
| Periódico | Use um agendador autorizado com acesso persistente às fontes. Defina frequência, fuso, recorte, destino e comportamento em falha. Valide uma execução inicial. |

- Para relatórios periódicos, use chaves estáveis por conta e período para evitar entregas duplicadas. Registre falhas parciais por fonte e respeite os limites de API. Se não houver agendador ou acesso persistente, entregue a análise disponível e indique a etapa pendente.
- Envie o relatório para terceiros somente se o usuário autorizar o canal e os destinatários. Proteja dados privados da conta e o material exportado.

## 4. Entregar

Inclua período, fontes, cobertura, métricas com definições, comparação, achados e testes priorizados. Em relatórios recorrentes, informe próxima execução quando confirmada e o estado de cada integração. Em instalações parciais, se alguma skill irmã referenciada não estiver instalada localmente, aplique a verificação mínima equivalente e registre o que ficou fora de escopo ou pendente em vez de falhar.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Analise o desempenho de conteúdo publicado comparando a retenção de público dos Shorts da mesma conta do YouTube nas primeiras 48 horas. Se vídeos com uma demonstração nos três primeiros segundos mantiverem mais espectadores nessa janela, proponha testar a abertura no próximo roteiro. Registre o tamanho da amostra e confira a mesma métrica após publicar.

## Skills relacionadas

- [email-marketing-campaigns](../email-marketing-campaigns/SKILL.md) para medir campanhas de e-mail.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
