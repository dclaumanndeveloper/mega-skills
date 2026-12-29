---
name: jupyter-kernel-development
description: "Use when building custom Jupyter kernels for notebook cell execution, completion, inspection and rich outputs. Use para criar kernels Jupyter para linguagens próprias com execução de células, estado de sessão e visualização em notebooks."
---

# Desenvolvimento de kernels Jupyter

## Parte 1 — Análise e planejamento

1. Identifique linguagem, runtime, clientes de notebook, ambiente Python e interpretador ou REPL existente. Defina a gramática de uma célula e a duração do estado.
2. Mapeie os pedidos kernel_info, execute, complete e inspect para operações do runtime. Documente respostas no canal shell, resultados e estado no IOPub, mensagens de controle, sinal de atividade e política de entrada.
3. Defina o estado após erros, repetição de células, interrupções, limpeza e reinicialização. Trate saídas salvas e metadados do notebook como entradas não confiáveis.
4. Defina limites de memória, tempo e saída. Isole cargas não confiáveis em processos descartáveis com acesso restrito a credenciais, arquivos e rede. Proteja os arquivos de conexão e use a interface local.

Em **modo somente leitura**, grave apenas relatórios. Não instale kernels nem execute células. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e testes

1. Use uma biblioteca mantida para enquadramento, assinatura e correlação das mensagens. Registre um kernelspec de nome exclusivo com caminhos absolutos do interpretador e do script e o marcador {connection_file}.
2. Direcione a execução para um runtime por kernel. Respeite o modo silencioso, a contagem e as permissões de entrada. Envie erros estruturados e retorne ao estado ocioso. Evite efeitos colaterais na inspeção e nas sugestões.
3. Forneça text/plain como alternativa, tabelas HTML com conteúdo escapado e gráficos SVG ou PNG de tamanho limitado. Evite conteúdo ativo. Teste clientes com preferências MIME distintas.
4. Trate interrupções, encerre processos travados e libere recursos ao desligar. Confirme que reiniciar limpa o estado e que kernels independentes não compartilham variáveis.
5. Selecione ambiente e kernel no JupyterLab e VS Code. Execute um notebook confiável do início, repita células fora de ordem, interrompa, reinicie e compare resultados. Registre versões e caminhos não testados.

## Referência executável

Mantenha a skill do REPL instalada ao lado desta. Em `scripts/`, num ambiente virtual novo com Python 3.12, rode `python -m pip install -r requirements.txt` e depois `python test_kernel.py`. O teste usa um kernelspec temporário e portas locais.
Execute `python kernel.py --install` uma vez nesse ambiente. Selecione Mega Integers em `example.ipynb`. Remova o diretório do kernelspec exibido antes de mover os scripts ou excluir o ambiente.
Use uma expressão ou atribuição inteira por célula, até 512 caracteres. Use `:vars` para tabela ou barras com sinal em ordem alfabética, limitadas a 100 unidades, e `:reset` para limpar variáveis. O exemplo local não oferece isolamento do sistema operacional.

## Entrega

Entregue kernel, instruções de instalação e remoção, notebook, matriz de clientes, testes e limites. Em revisão ou auditoria completa, gere relatórios técnicos em `.md` e `.pdf` seguindo project-review-router. Em instalação parcial, adapte a interface do runtime ou instale a skill do REPL para o exemplo. Renderize o Markdown em PDF com resumo, evidências, severidade, ações e limites.

### Exemplo

Atribua 21 a total em uma célula e avalie total*2 em outra. Confira o resultado 42. Reinicie o kernel e confirme que total está indefinido.

## Skills relacionadas

- [repl-and-interactive-console-development](../repl-and-interactive-console-development/SKILL.md)
- [compiler-and-transpiler-development](../compiler-and-transpiler-development/SKILL.md)
- [hands-on-lab-autograding](../hands-on-lab-autograding/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
