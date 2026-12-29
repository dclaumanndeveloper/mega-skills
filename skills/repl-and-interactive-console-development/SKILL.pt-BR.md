---
name: repl-and-interactive-console-development
description: "Use when building a REPL or interactive console with session state, multiline input, history and completion. Use para desenvolver consoles interativos REPL com sessões isoladas, histórico, autocompletar e avaliação restrita de expressões."
---

# Desenvolvimento de consoles interativos e REPL

## Parte 1 — Análise e planejamento

1. Identifique runtime, parser, recursos do terminal, limites de confiança e origem da entrada, humana ou por pipe. Reutilize a implementação da linguagem.
2. Defina prompts, regras de continuação, comandos, inspeção, erros, cancelamento, reinicialização e fim de arquivo. Diferencie entrada incompleta de sintaxe inválida.
3. Delimite por sessão as variáveis, entradas pendentes, sugestões e histórico. Decida o que pode persistir, onde e por quanto tempo.
4. Defina limites de entrada, aninhamento, trabalho, memória, tempo e saída. Para programas não confiáveis, planeje processos isolados com cotas do sistema, privilégios mínimos e encerramento externo.

Em **modo somente leitura**, grave apenas relatórios e não execute expressões recebidas. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e testes

1. Separe leitura, análise, avaliação e exibição. Acumule instruções incompletas, descarte entradas inválidas e atualize variáveis apenas após sucesso. Envie diagnósticos para stderr.
2. Permita apenas sintaxe, tipos e operações especificados. Rejeite nós incompatíveis antes de produzir efeitos. Evite executar funções do usuário ao sugerir nomes e inspecionar valores.
3. Ofereça histórico privado opcional com retenção limitada e exclusão de entradas sensíveis. Nunca reexecute o histórico ao iniciar. Separe usuários e projetos.
4. Cancele entradas pendentes ao interromper. Ao reiniciar, libere recursos e limpe variáveis. Defina a limpeza após tempo excedido, desconexão e fim de arquivo.
5. Teste terminal e pipe, expressões inválidas, recuperação multilinha, sugestões, permissões do histórico, limites e isolamento de sessões simultâneas. Compare latência e pico de memória com o plano.

## Referência executável

Em `scripts/` no Linux com Python 3.10+ e readline, rode `python3 -B test_console.py` e `python3 console_demo.py`. Use Tab para completar nomes, parênteses para continuar na linha seguinte e os comandos `:vars`, `:cancel`, `:reset` e `:quit`.
Use `--history CAMINHO` apenas em diretório privado confiável com um único gravador. Até 100 linhas ficam em texto simples ao sair normalmente. Comece cada linha sensível com espaço para omiti-la. Reiniciar mantém o histórico.
O exemplo local aceita atribuições inteiras, +, -, *, // e negação. Limita a entrada a 512 caracteres, as variáveis a 32 e a magnitude a 128 bits. A avaliação verifica um prazo de 100 ms. Cada sessão mantém estado próprio no mesmo processo, sem isolamento do sistema operacional ou limite rígido de memória.

## Entrega

Entregue console, referência de comandos, limites de segurança, testes, medições e pendências. Em revisão ou auditoria completa, gere relatórios técnicos em `.md` e `.pdf` seguindo project-review-router. Em instalação parcial, renderize o Markdown em PDF com resumo, evidências, severidade, ações e limites.

### Exemplo

Digite `x=(1+` e depois `2)*3` na linha seguinte. Confira o resultado 9, tente `x=1//0` e confirme que `:vars` ainda mostra 9. Uma segunda sessão deve começar vazia.

## Skills relacionadas

- [cli-design-and-development](../cli-design-and-development/SKILL.md)
- [compiler-and-transpiler-development](../compiler-and-transpiler-development/SKILL.md)
- [debug-adapter-development](../debug-adapter-development/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
- [jupyter-kernel-development](../jupyter-kernel-development/SKILL.md)
