---
name: toolchain-and-version-manager-development
description: "Use when building toolchain or runtime version managers with project pins, automatic switching and offline installation. Use para criar gerenciadores de versões de compiladores e runtimes com seleção automática por projeto, isolamento e cache offline."
---

# Desenvolvimento de gerenciadores de versões e toolchains

## Parte 1 — Análise e planejamento

1. Identifique sistemas operacionais, arquiteturas, ABIs, requisitos de runtime e compatibilidade dos compiladores. Separe as ferramentas locais dos alvos de compilação cruzada.
2. Defina a identidade dos conjuntos de ferramentas, os canais de distribuição e a ordem de seleção. Especifique o comportamento em projetos aninhados, versões ausentes, inválidas ou indisponíveis.
3. Mapeie registros confiáveis, somas de verificação, chaves de assinatura, armazenamento offline e limites de credenciais. Nunca permita que um arquivo de versão do projeto escolha executáveis ou registros arbitrários.
4. Planeje instalações simultâneas de diferentes versões, ativação atômica, reversão, retenção do cache, gravações concorrentes e remoção de versões ainda referenciadas por projetos.

Em **modo somente leitura**, preserve instalações, versões fixadas e configurações de ambiente e grave apenas relatórios. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e testes

1. Resolva uma versão exata compatível. Verifique procedência e conteúdo antes de ativar. Prepare os arquivos em diretório privado, valide caminhos e publique atomicamente.
2. Procure a versão na pasta atual e depois nas pastas superiores. Evite downloads implícitos. Inicie um executável confiável por caminho absoluto e limite PATH e variáveis de runtime ao processo filho.
3. Ofereça comandos para instalar, atualizar, fixar, consultar, executar e remover versões. Preserve a versão anterior após atualizações. Permita restaurar sem acesso à rede.
4. Teste projetos aninhados, atualizações com falha, versões ausentes, cache corrompido, executáveis alterados e isolamento de processos. Valide cada sistema no CI e registre arquiteturas não testadas.
5. Confira os resultados do compilador com o runtime ou biblioteca selecionada. Diferencie atualizações do compilador de mudanças apenas na biblioteca.

## Referência executável

Mantenha instaladas as skills do gerenciador de pacotes, compilação incremental e compilador. Em `scripts/` com Python 3.12, rode `python -B test_toolchain.py`. Em um projeto descartável, invoque o caminho absoluto de toolchain.py com Python.
Execute `install 1.0.0`, `pin 1.0.0`, `current`, `run "base*2"` e `update 1.1.0`. Use pin para trocar para uma versão instalada. Após `remove 1.0.0`, use `install 1.0.0 --offline`. A remoção preserva downloads e mantém os arquivos de versão existentes.
O arquivo .mega-version mais próximo seleciona o conjunto. Cada versão combina uma cópia do mesmo compilador local com uma versão exata do pacote base. Use --registry com índice local ou URL HTTPS confiável que forneça base. Para acesso privado use --private e MEGA_REGISTRY_TOKEN.
Use um diretório privado com um gravador, por padrão ~/.mega-tools. Informe --home antes do comando e separe diretórios por registro. O exemplo compara os scripts instalados com os originais locais confiáveis e não baixa código executável.

## Entrega

Entregue CLI, matriz de compatibilidade, regras de seleção, passos de reversão, evidências dos testes e limites. Em revisão ou auditoria completa, gere relatórios técnicos em `.md` e `.pdf` seguindo project-review-router. Em instalação parcial, instale as três dependências ou adapte a interface de pacotes. Renderize o Markdown em PDF com resumo, evidências, severidade, ações e limites.

### Exemplo

Execute base*2 com 1.0.0 e espere 40. Atualize a pasta principal para 1.1.0 e fixe 1.0.0 em uma subpasta. Confira se a pasta principal retorna 42 e a subpasta continua retornando 40.

## Skills relacionadas

- [package-manager-development](../package-manager-development/SKILL.md)
- [package-registry-development](../package-registry-development/SKILL.md)
- [compiler-and-transpiler-development](../compiler-and-transpiler-development/SKILL.md)
- [incremental-compilation-and-cache](../incremental-compilation-and-cache/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
