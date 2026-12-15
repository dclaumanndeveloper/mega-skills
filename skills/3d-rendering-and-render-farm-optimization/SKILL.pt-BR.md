---
name: 3d-rendering-and-render-farm-optimization
description: "Use when optimizing 3D rendering with Blender Cycles, Eevee or Unreal Engine, benchmarking GPUs, distributing frames across a render farm or resuming failed jobs. Use para otimizar renderização 3D, medir custos e memória, distribuir quadros entre máquinas e retomar renderizações interrompidas."
---

# Otimização de renderização 3D e processamento distribuído

## Parte 1 — Análise e diagnóstico

1. Identifique versão da cena, motor, câmeras, intervalo de quadros, resolução, taxa, passes, gestão de cor, prazo e orçamento. Registre requisitos de qualidade e escolha planos leves, típicos e pesados, incluindo sequências com movimento.
2. Inventarie por máquina CPU, RAM, GPU, VRAM, drivers, dispositivos reconhecidos pelo motor, armazenamento e rede. Confira versões, extensões, licenças, fontes, texturas e caches de simulação. Registre dados indisponíveis sem estimá-los como medições.
3. Examine registros existentes. Separe carregamento, compilação de shaders, construção da geometria, traçado de raios, redução de ruído e escrita. Relacione picos de memória a texturas, subdivisão, instâncias, volumes e reflexos. Defina uma configuração de referência reproduzível.
4. Compare execução local e nuvem. Estime prazo dividindo quadros por vazão agregada medida para cenas equivalentes e acrescente preparação e transferências. Multiplique as horas de cada máquina pela tarifa e some os custos de armazenamento e tráfego. Explicite hipóteses, moeda e margem para falhas. Exija autorização para despesas e envio externo.

Em **modo somente leitura**, entregue diagnóstico e plano de teste em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Não altere configurações, inicie renderizações nem provisione recursos.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

## Parte 2 — Implementação e validação

1. Em cópia versionada, automatize a seleção de dispositivos compatíveis e confirme no registro qual processou o quadro piloto. No Cycles, compare CPU e GPU disponíveis com a mesma cena. No Eevee, avalie sombras, amostragem e reflexos. No Unreal Movie Render Queue, teste aquecimento e amostras espaciais e temporais.
2. Meça a referência e varie um parâmetro por vez. Teste amostragem adaptativa, limites de reflexões e redução de ruído quando suportados. Ajuste texturas e subdivisão conforme cobertura em tela. Compare tempo, RAM e VRAM com a mesma resolução e tratamento de cor. Reverta ganhos que introduzam cintilação, borrões ou perda de detalhes.
3. Fixe versões, sementes, ativos e caches em um manifesto com identificador da cena, configuração, plano, quadro, passe e saída. Valide um quadro comum em cada tipo de máquina. Distribua quadros independentes em lotes proporcionais à vazão. Preserve a ordem de simulações sem cache e inclua preparação para efeitos temporais.
4. Reserve cada tarefa com prazo renovável. Grave imagens em arquivos temporários exclusivos. Antes de publicar, confirme a reserva e valide decodificação completa, dimensões, canais, passes e versão. Publique atomicamente sem sobrescrever resultados válidos de outro executor. Monte o vídeo após conferir toda a sequência.
5. Monitore quadros únicos validados sobre o total, vazão recente, tempo restante, memória, erros e custo acumulado. Ao reiniciar, reconcilie manifesto e arquivos. Reenvie apenas saídas ausentes, inválidas ou incompatíveis sem reserva ativa. Limite tentativas com espera progressiva. Isole falhas recorrentes e pause ao atingir o orçamento.
6. Compare trechos consecutivos com a referência em velocidade normal e a 100%. Verifique transições entre máquinas, ruído, movimento, transparência e cor. Confira ordem, duração e quadros ausentes. Documente como restaurar a configuração anterior e mantenha versões separadas.

## Entrega

Entregue configurações reproduzíveis, manifesto, saídas verificadas e comparativo de tempo por quadro, memória, qualidade e custo. Separe projeções de medições e liste máquinas, motores e testes pendentes. Se houver apenas uma máquina, valide a retomada local e identifique a distribuição como não testada.

### Exemplo

Em uma pasta temporária com três quadros PNG, mantenha o primeiro válido, trunque uma cópia no segundo e deixe o terceiro ausente. A retomada deve renderizar apenas 2 e 3. Confirme que o primeiro permaneceu intacto e que uma nova execução não agenda trabalho.

Para simular líquidos, ondas e interação da água com objetos, use [fluid-and-water-simulation](../fluid-and-water-simulation/SKILL.md).

Para gerar fumaça, fogo e efeitos atmosféricos volumétricos, use [volumetric-fire-smoke-and-atmospherics](../volumetric-fire-smoke-and-atmospherics/SKILL.md).

Para simular a dinâmica, as articulações e a fragmentação de objetos sólidos, use [rigid-body-and-fracture-simulation](../rigid-body-and-fracture-simulation/SKILL.md).

Para consolidar ativos em uma cena editável e validar a transferência entre ferramentas, use [3d-scene-assembly-and-interoperability](../3d-scene-assembly-and-interoperability/SKILL.md).

## Skills relacionadas

- [cloth-hair-and-fur-simulation](../cloth-hair-and-fur-simulation/SKILL.md)
- [narrated-animated-video](../narrated-animated-video/SKILL.md)
- [visual-effects-and-compositing](../visual-effects-and-compositing/SKILL.md)
- [video-quality-control-and-export](../video-quality-control-and-export/SKILL.md)

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
