---
name: hands-on-learning-lab-design
description: "Use when a course needs a hands-on lab with a reproducible starter project, notebook, or sample database. Use ao criar ou revisar laboratórios práticos com ambiente reproduzível."
---

# Criação de laboratórios práticos para cursos

## Parte 1 — Leitura e planejamento

1. Defina o objetivo observável, a tarefa e o que o aluno deve entregar ou demonstrar. Indique pré-requisitos, tempo estimado, ferramentas disponíveis e quais aspectos serão avaliados. Dê ao aluno um cenário e condições de sucesso que permitam abordagens equivalentes.
2. Escolha o formato adequado à tarefa, como projeto inicial, notebook ou banco local. Documente o estado inicial, os sistemas e versões suportados, as dependências, os requisitos de hardware e a necessidade de conexão. Planeje dados sintéticos que cubram casos comuns e casos de borda relevantes.
3. Defina o que preparar, verificar, reiniciar e remover. Separe recursos e credenciais do laboratório dos recursos pessoais ou do projeto. Para bancos ou serviços compartilhados, defina nomes e conexões exclusivos da atividade e como validar o destino antes de qualquer reinicialização.

## Parte 2 — Implementação e validação

1. Prepare os arquivos iniciais com dependências e dados de exemplo versionados. Documente instalação, verificação de prontidão, execução, entrega e solução de falhas previsíveis. Mantenha as instruções para o aluno e o material de correção em locais apropriados aos seus públicos.
2. Torne a preparação repetível. Forneça um modo de restaurar o estado inicial que confirme a propriedade dos recursos por um marcador ou manifesto antes de modificá-los. Para bancos, use credenciais restritas e confirme a identidade do banco na mesma conexão usada para restaurar os dados. Se o destino for ambíguo, preserve os dados e indique como corrigir a configuração. Documente o que será descartado e como salvar o trabalho antes de reiniciar. Em caso de colisão, escolha um endereço ou nome livre ou interrompa a preparação.
3. Valide resultados e propriedades da solução com base no objetivo pedagógico. Em SQL, por exemplo, compare valores e multiplicidade das linhas esperadas e inclua a ordem somente quando ela fizer parte do requisito. Use `learning-assessment-design` quando houver pontuação ou rubrica. Teste uma solução correta, uma alternativa equivalente e uma incorreta que pareça plausível.
4. Execute como aluno em um ambiente limpo, sem depender de arquivos, credenciais ou caches da máquina de autoria. Verifique instalação, dados iniciais, execução, salvamento, reinicialização após mudanças e nova execução. Simule uma falha de preparação e confira a recuperação. Em um teste com recursos descartáveis, aponte a reinicialização para um destino alheio ao laboratório e confirme que seus dados permanecem intactos. Quando houver perfis de ambiente diferentes, registre quais foram verificados e as limitações encontradas.

Entregue as instruções do aluno, o ambiente ou arquivos iniciais, os dados de exemplo, os critérios de validação e os passos de reinicialização. Registre os testes realizados e os cenários ainda pendentes.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para um laboratório de API REST, entregue um projeto inicial que sobe com um comando, um banco local com dados fictícios, o objetivo observável ("crie e liste um pedido"), o tempo estimado de 40 minutos, as instruções de reinício e um teste que a pessoa roda para verificar o próprio resultado.

## Skills relacionadas

- [workshop-and-live-training-facilitation](../workshop-and-live-training-facilitation/SKILL.md) para conduzir os laboratórios em uma sessão ao vivo.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
