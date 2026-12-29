---
name: jit-compiler-development
description: "Use when developing a just-in-time (JIT) compiler for a bytecode runtime with hot path detection, native code caching and interpreter fallback. Use para criar compiladores JIT com compilação dinâmica, cache de código nativo e retorno ao interpretador."
---

# Desenvolvimento de compiladores JIT

## Parte 1 — Análise e planejamento

1. Identifique interpretador, instruções, limites dos valores, efeitos observáveis e semântica dos erros. Meça programas representativos e conte execuções de funções ou blocos frequentes.
2. Defina a representação intermediária (IR), o fluxo de controle, as verificações e o estado do interpretador em cada saída. Compare LLVM e Cranelift por plataformas atendidas, custo inicial e qualidade do código.
3. Estime quantas execuções compensam a compilação. Limite tempo de compilação, código gerado, cache e memória. Mantenha o interpretador como referência independente de correção.
4. Defina limites de confiança. Valide o bytecode antes da tradução. Use ferramentas mantidas e isolamento externo para cargas não confiáveis.

Em **modo somente leitura**, grave apenas relatórios. Não execute programas recebidos. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e testes

1. Conte execuções e compile trechos frequentes elegíveis. Traduza operações verificadas para IR tipada. Calcule constantes antecipadamente apenas se preservar estouros, exceções e ordem de avaliação.
2. Valide as premissas da especialização. Em caso de falha, retome a interpretação na posição mapeada. Reinicie apenas blocos puros sem efeitos observáveis.
3. Identifique artefatos em cache pelo programa imutável, premissas, versão do runtime e plataforma. Limite entradas e descarte código obsoleto com segurança.
4. Compare resultados e erros com o interpretador em casos gerados, limites numéricos, instruções incompatíveis, falhas do compilador e remoção de entradas. Confira limites de recursos nos dois caminhos.
5. Meça separadamente compilação com primeira chamada, execução com cache aquecido e interpretação. Informe custo da validação, carga, variação e regressões. Evite metas de velocidade dependentes de hardware no CI.

## Referência executável

Mantenha a skill da VM MSV1 ao lado desta. Em `scripts/`, num ambiente Python 3.12 novo, rode `python -m pip install -r requirements.txt`, `python -B test_jit.py` e `python -B benchmark.py`.
Por padrão, Runtime compila na terceira chamada e guarda até 16 programas por instância de uso sequencial. Traduz aritmética linear de inteiros de 64 bits com sinal para Wasm e usa Wasmtime com Cranelift. Desvios, chamadas e valores intermediários fora da faixa seguem no interpretador.
O benchmark força compilação imediata. Compara chamadas públicas para 1 e 64 somas pela mediana de cinco lotes de 500. A VM valida cada chamada. O JIT reaproveita a validação e pode simplificar constantes. Programas curtos podem ficar mais lentos mesmo após o aquecimento.

## Entrega

Entregue compilador, critérios de elegibilidade, caminhos de retorno ao interpretador, testes, medições e limites. Em revisão ou auditoria completa, gere relatórios técnicos em `.md` e `.pdf` seguindo project-review-router. Em instalação parcial, instale a skill da VM ou adapte as interfaces do verificador e do interpretador. Renderize o Markdown em PDF com resumo, evidências, severidade, ações e limites.

### Exemplo

Execute quatro vezes o mesmo programa MSV1 que multiplica 7 por 6. Confira o resultado 42 e uma única compilação. Insira uma chamada CALL válida e confirme o retorno ao interpretador.

## Skills relacionadas

- [virtual-machine-and-bytecode-development](../virtual-machine-and-bytecode-development/SKILL.md)
- [compiler-and-transpiler-development](../compiler-and-transpiler-development/SKILL.md)
- [webassembly-development-and-integration](../webassembly-development-and-integration/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
