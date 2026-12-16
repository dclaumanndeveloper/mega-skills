---
name: script-supervision-and-continuity
description: "Use when supervising script continuity across out-of-order shoots, logging slates and takes, matching action and flagging missing coverage for editors. Use para atuar como continuísta, registrar claquetes e tomadas, conferir a continuidade narrativa e visual entre cenas e apontar lacunas de cobertura para a montagem."
---

# Supervisão de roteiro e continuidade cinematográfica

Para transferir cartões com verificação, preparar proxies e gerar diárias para revisão, use [on-set-media-management-and-dailies](../on-set-media-management-and-dailies/SKILL.md).

## Parte 1 — Análise e planejamento

1. Reúna roteiro aprovado e revisões, lista de planos, ordens do dia, registros de câmera e som e referências disponíveis. Preserve os IDs das cenas. Separe ordem de filmagem, ordem de montagem e cronologia da história, incluindo flashbacks, elipses e histórias paralelas.
2. Para cada cena, registre dia e hora na história, local, personagens, o que cada um já sabe e as falas e ações indispensáveis. Relacione o estado de entrada ao de saída da cena anterior na mesma linha narrativa. Marque mudanças intencionais e a revisão que as justifica.
3. Prepare fichas de entrada e saída para figurino, maquiagem, cabelo, objetos, cenário e luz. Registre posição, mão usada, direção de movimento, eixo e olhar. Escolha referências identificadas por cena e tomada para recompor o estado correto em outra diária.
4. Mapeie cada fala e ação aos planos previstos. Defina quais momentos precisam aparecer dos dois lados de um corte e quais podem ser cobertos por uma reação ou detalhe. Sem material gravado, limite a análise ao roteiro e às lacunas do planejamento.

Em **modo somente leitura**, preserve fontes e registros de produção. Grave apenas os relatórios com `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Registro e validação

1. Gere uma planilha XLSX com abas de cronologia, tomadas, cobertura e pendências. Vincule `diária | cena | plano | claquete | tomada | câmera | arquivo de imagem | áudio | entrada e saída | fps | revisão`. Em animação ou vídeo gerado por IA, use o ID e a versão da renderização quando não houver claquete.
2. Confronte o registro com os arquivos e a fala efetiva. Anote improvisos, omissões, mudanças de ação e indicações da direção com origem e data. Preserve as versões anteriores. Marque dados ausentes como desconhecidos e separe preferência da direção de avaliação técnica.
3. Localize quadros equivalentes pelo gesto ou fala e registre arquivo e tempo de cada referência. Use FFmpeg para extrair quadros e OpenCV para alinhar regiões comparáveis por pontos fixos quando disponíveis. Compare contornos e deslocamentos dos objetos e confira os quadros vizinhos em movimento.
4. Trate diferenças automáticas como indícios. Verifique perspectiva, oclusão, espelhamento, iluminação e intenção narrativa antes de confirmar uma quebra. Se os ângulos impedirem a comparação, registre a incerteza. Sem ferramentas de visão, faça confronto manual quando possível e indique o que ficou pendente.
5. Cruze as ações obrigatórias com as tomadas utilizáveis. Diferencie material ainda não recebido de cobertura comprovadamente ausente. Para cada lacuna, indique uma tomada alternativa, inserto ou regravação mínima, com fala, gesto, enquadramento e estado a recompor.
6. Reabra a planilha e confira IDs duplicados, vínculos, intervalos e referências de imagem e som. Após novas tomadas ou revisões, reavalie as cenas dependentes e só encerre pendências com evidência. Encaminhe as opções à montagem sem alterar os originais.

## Entrega

Entregue fichas de continuidade, XLSX e relatório técnico em `.md` e `.pdf`, inclusive em revisão ou auditoria completa. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown em PDF com resumo, cobertura por cena, evidências, severidade, ações e limites. Confira a legibilidade e os totais entre formatos e informe falhas de geração.

### Exemplo

No plano geral, a personagem pousa uma xícara antes da última palavra. No detalhe, ainda segura a xícara ao terminar a fala. Confira o gesto em outra tomada e indique à montagem qual trecho preserva a ação.

## Skills relacionadas

- [video-shooting-and-cinematography](../video-shooting-and-cinematography/SKILL.md)
- [professional-video-editing](../professional-video-editing/SKILL.md)
- [audiovisual-production-planning-and-budgeting](../audiovisual-production-planning-and-budgeting/SKILL.md)
- [animated-character-consistency](../animated-character-consistency/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
