---
name: incremental-compilation-and-cache
description: "Use when implementing incremental compilation, module dependency graphs, artifact caching and selective invalidation. Use para implementar compilação incremental por módulo, cache de artefatos e recompilação seletiva de dependências."
---

# Compilação incremental e cache de artefatos

## Parte 1 — Análise e planejamento

1. Identifique unidades de compilação, entradas geradas, descoberta de dependências, versão do compilador, opções, destino, runtime e saídas observáveis. Registre a compilação limpa como referência.
2. Modele importações e dependências reversas. Detecte módulos ausentes e ciclos antes de agendar o trabalho. Rejeite ciclos incompatíveis ou compile grupos fortemente conexos em conjunto.
3. Defina identificadores para código, ferramentas, opções e interfaces exportadas. Inclua corpos de funções expandidas, macros e constantes quando afetarem consumidores. Normalize apenas alterações comprovadamente irrelevantes. Preserve separadamente diagnósticos e mapas que dependem de posições.
4. Defina responsáveis pelo cache, retenção, concorrência e recuperação. Meça compilações limpas, sem alterações e após edições em projetos representativos.

Em **modo somente leitura**, preserve código, artefatos e cache e grave apenas relatórios. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e testes

1. Capture um conjunto consistente de entradas. Calcule chaves estáveis com serialização ordenada. Invalide unidades removidas ou renomeadas e dependências alteradas. Interrompa a propagação apenas quando o contrato visível ao consumidor permanecer igual.
2. Agende unidades prontas com paralelismo limitado. Aguarde o sucesso dos pré-requisitos antes de consumir as saídas. Mantenha a ordem dos artefatos determinística.
3. Valide artefatos antes de reutilizá-los. Reconstrua entradas danificadas e publique atomicamente após sucesso. Coordene gravações, separe domínios de confiança e evite desserializar conteúdo executável do cache.
4. Compare artefatos e comportamento das compilações completa e incremental após edições, reversões, atualizações, mudanças de dependências, corrupção e falhas. Confira se uma falha preserva o cache anterior.
5. Informe acertos, faltas, unidades recompiladas, tempo e armazenamento. Use a mesma quantidade de trabalhadores e inclua o custo de leitura e gravação. Evite metas de velocidade dependentes da máquina no CI.

## Referência executável

Mantenha a skill do compilador ao lado desta. Em `scripts/` com Python 3.10+, rode `python3 -B incremental.py example.json .demo-cache` duas vezes. Acrescente `--clean` para ignorar o cache ou `--workers 1` para execução sequencial. Rode `python3 -B test_incremental.py` e `python3 -B benchmark.py`.
Cada chave JSON nomeia um módulo de expressão inteira. Seu valor exportado é toda a interface. O exemplo analisa os tokens de todas as fontes e armazena instruções de pilha sem posições, com importações resolvidas. Threads processam módulos independentes em lotes.
Use um diretório dedicado e confiável com um único gravador. As somas de verificação detectam danos acidentais. O exemplo regrava um manifesto quando há mudanças e não autentica entradas de cache compartilhado.

## Entrega

Entregue grafo de dependências, regras de chaves, implementação do cache, testes comparativos, medições e limites. Em revisão ou auditoria completa, gere relatórios técnicos em `.md` e `.pdf` seguindo project-review-router. Em instalação parcial, instale a skill do compilador ou adapte as interfaces de análise léxica e compilação. Renderize o Markdown em PDF com resumo, evidências, severidade, ações e limites.

### Exemplo

Altere price de 10 para 11 em uma cópia de example.json. Apenas price, subtotal e total devem recompilar. Confira o total 46 e compare com uma compilação limpa.

## Skills relacionadas

- [compiler-and-transpiler-development](../compiler-and-transpiler-development/SKILL.md)
- [monorepo-build-and-ci](../monorepo-build-and-ci/SKILL.md)
- [language-server-development](../language-server-development/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
- [package-manager-development](../package-manager-development/SKILL.md)
