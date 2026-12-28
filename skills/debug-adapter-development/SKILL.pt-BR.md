---
name: debug-adapter-development
description: "Use when implementing Debug Adapter Protocol (DAP) adapters for breakpoints, stepping and runtime inspection in editors. Use para desenvolver adaptadores de depuração DAP com pontos de parada condicionais, execução passo a passo e inspeção de pilha e variáveis."
---

# Desenvolvimento de adaptadores de depuração

## Parte 1 — Análise e planejamento

1. Identifique linguagem, runtime, API do depurador, versões dos editores e permissões para iniciar ou conectar processos. Obtenha um programa mínimo reproduzível.
2. Mapeie caminhos, posições no código gerado, numeração de linhas, threads, quadros da pilha e escopos para DAP. Separe análise estática (LSP) do estado da execução pausada.
3. Descreva inicialização, configuração, pausa, retomada e desconexão. Defina quem controla os processos iniciados e preserve por padrão os processos já existentes.
4. Defina limites para tempo de avaliação, profundidade das variáveis, memória, latência de pausa e exposição de dados sensíveis.

Em **modo somente leitura**, grave apenas relatórios. Não inicie processos nem conecte o depurador. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e testes

1. Envie JSON via stdio com Content-Length em bytes. Correlacione request_seq, negocie capacidades em initialize e emita initialized quando puder receber pontos de parada.
2. Substitua pontos de parada por arquivo, valide posições executáveis e restrinja condições a uma gramática sem efeitos colaterais. Aguarde configurationDone quando negociado.
3. Implemente continue, next e, quando disponíveis, stepIn e stepOut. Emita stopped com motivo e thread. Resolva stackTrace → scopes → variables e invalide referências ao retomar.
4. Permita apenas expressões de leitura com custo limitado. Rejeite chamadas e mutações. Oculte segredos em logs e prévias de variáveis.
5. Para sessões remotas autorizadas, execute o adaptador em canal SSH autenticado com identidade do servidor verificada e conta restrita. Limite o runtime à interface local, confira o proprietário do processo e feche túneis ao desconectar. Teste a recusa de acessos indevidos.
6. No VS Code e Cursor, registre contributes.debuggers com executável e tipo correspondente em launch. No Neovim, configure nvim-dap com adaptador executável e o mesmo tipo. Confira caminhos e pausas em cada cliente.
7. Teste condições falsas, referências expiradas, pedidos incompatíveis e encerramento. Compare p95 da latência de pausa e pico de memória em sessões repetidas com os limites planejados.

## Referência local

Em `scripts/`, rode `python3 -B test_adapter.py` com Python 3.10+. Configure `python3` com o caminho absoluto de `adapter.py` como argumento, use launch e abra `counter.demo` pelo caminho absoluto.
O adaptador simula apenas o contador incluído, a partir de zero, com uma thread e um quadro. As posições começam em 1. Aceita condições como `x == 1` e avalia apenas `x`. Não permite conexão remota nem execução de código arbitrário.

## Entrega

Entregue adaptador, configurações dos editores, matriz de capacidades, resultados dos testes, medições e limites. Em revisão ou auditoria completa, gere relatórios técnicos em `.md` e `.pdf` seguindo project-review-router. Em instalação parcial, renderize o Markdown em PDF com resumo, evidências, severidade, ações e limitações.

### Exemplo

Configure um ponto de parada condicional na linha 2 com `x == 1`. Inspecione Locals, avance uma linha e confirme que x vale 3 antes de continuar até o fim.

## Skills relacionadas

- [language-server-development](../language-server-development/SKILL.md)
- [compiler-and-transpiler-development](../compiler-and-transpiler-development/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
