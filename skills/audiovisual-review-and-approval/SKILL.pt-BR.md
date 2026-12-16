---
name: audiovisual-review-and-approval
description: "Use when coordinating collaborative video reviews, reconciling timecoded feedback across cuts, tracking revisions and recording explicit client sign-off. Use para consolidar comentários por cena e código de tempo, acompanhar correções entre versões e registrar aprovação explícita do corte audiovisual."
---

# Revisão colaborativa e aprovação audiovisual

## Parte 1 — Análise e planejamento

1. Identifique o corte de referência por ID imutável de versão ou hash. Registre duração, taxa de quadros, código de tempo inicial e convenção de contagem (drop-frame ou não). Confirme quais pessoas comentam, quem decide conflitos e quais aprovações são necessárias por entrega.
2. Importe comentários do Frame.io com acesso autorizado ou leia exportações CSV, JSON e anotações fornecidas. Preserve mensagens, respostas e autoria. Organize cada pedido em `ID | versão | cena | início–fim | autor | alteração | prioridade | responsável | estado | evidência`.
3. Converta posições do vídeo de revisão para a linha do tempo considerando cartelas extras e diferenças de início. Confira quadros de referência no começo e no fim. Mantenha comentários gerais sem posição e marque referências ambíguas para confirmação.
4. Agrupe duplicatas preservando os IDs originais. Classifique bloqueios, correções obrigatórias e sugestões. Para pedidos incompatíveis, registre alternativas e impacto, encaminhe a decisão ao responsável e avance nos itens independentes. Defina um critério verificável por alteração.

Em **modo somente leitura**, grave apenas relatórios. Não edite projetos, crie marcadores, responda a comentários ou altere aprovações. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e validação

1. Duplique a sequência e identifique a rodada. Crie marcadores no Premiere Pro ou DaVinci Resolve pela integração disponível, usando versão e ID do comentário para evitar duplicação. Sem integração, entregue uma tabela CSV com tempos, IDs e instruções e indique que a importação está pendente.
2. Aplique somente as alterações autorizadas com professional-video-editing. Preserve o corte anterior e registre a decisão, o responsável e os tempos antes e depois. Após cortes ou mudanças de velocidade, reposicione os comentários pela cena e pelos quadros de referência. Não transfira automaticamente comentários de cenas removidas.
3. Exporte uma versão identificada e compare trechos equivalentes lado a lado, alinhando a ação. Confira também áudio, legendas e transições adjacentes. Cruze cada pedido com o critério definido e registre evidência no novo corte. Diferencie aplicado, verificado, pendente e rejeitado com justificativa.
4. Prepare a prévia com resumo das mudanças e decisões em aberto. Compartilhe ou atualize o Frame.io apenas com autorização e acesso restrito aos destinatários previstos. Sem acesso, entregue a prévia localmente e mantenha o envio pendente.
5. Registre aprovação somente com decisão explícita dos aprovadores exigidos, data, escopo, evidência e ID exato da versão. Silêncio e comentários resolvidos não comprovam aceite. Mantenha bloqueios em aberto até correção ou dispensa documentada. Uma nova versão exige nova decisão. Trate publicação como ação separada.

## Entrega

Entregue a matriz de comentários, o histórico de decisões e, quando solicitados, os marcadores e o corte revisado. Gere o relatório técnico em `.md` e `.pdf`, inclusive em revisão ou auditoria completa. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown em PDF com resumo, versões, evidências, severidade, ações e limites. Verifique ambos os arquivos e informe falhas de geração.

### Exemplo

O cliente pede para corrigir um título aos 42 segundos da versão 2. A versão 3 removeu três segundos da abertura. Confira o título aos 39 segundos, registre os dois tempos e mantenha o aceite da versão 3 pendente até a confirmação.

## Skills relacionadas

- [professional-video-editing](../professional-video-editing/SKILL.md)
- [video-quality-control-and-export](../video-quality-control-and-export/SKILL.md)
- [media-asset-and-rights-management](../media-asset-and-rights-management/SKILL.md)
- [sponsored-content-production](../sponsored-content-production/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
