---
name: docker-compose-performance
description: "Use when measuring, monitoring, or improving Docker containers, Dockerfiles, or Docker Compose workloads in development or production (e.g. slow or memory-hungry containers, huge Docker images, Dockerfile optimization, multi-stage builds, slow image builds and build cache, Compose on WSL, multi-platform BuildKit cache invalidation). Use também para auditar, medir e otimizar desempenho de Docker, Dockerfiles e Docker Compose (p. ex.: contêineres lentos ou que estouram a memória, imagem Docker enorme, otimizar Dockerfile, build multi-stage, build de imagem lento e cache de build, Compose no WSL, invalidação de cache do BuildKit por arquitetura)."
---

# Desempenho de Docker e Docker Compose

Diagnostique o gargalo sob carga representativa, aplique a menor mudança sustentada pela evidência e verifique o efeito. Cubra observação sob demanda e monitoramento contínuo conforme o ambiente.

**Modo de execução:** em pedidos de revisão ou auditoria, permaneça em modo somente leitura (sem editar arquivos, alterar CI, fazer deploy ou executar mudanças no ambiente) e entregue apenas diagnóstico e plano priorizado. Avance para modo implementação somente quando o pedido autorizar alterações explicitamente.

## 1. Confirmar o ambiente e medir

- Confirme o contexto Docker, projeto, serviços, perfis, overrides, versões do Engine e Compose e limites do host ou da VM. Verifique a configuração efetiva com os mesmos arquivos e perfis usados na implantação. Use `docker compose config --quiet` para validar a configuração e consultas direcionadas para conferir valores. Proteja variáveis, credenciais e logs sensíveis.
- Observe `docker compose ps --all`, `docker compose stats`, logs e eventos disponíveis. Confirme a configuração efetiva de limites, reinícios e estado OOM com inspeção direcionada e, quando disponível, métricas de cgroups e do host. Um código 137 isolado é evidência insuficiente para classificar OOM.
- Registre a carga, duração, concorrência, volume de dados e estado do cache. Compare percentis de latência, vazão e erros com CPU, throttling, memória, OOM, I/O, rede e uso das dependências. Em produção, use telemetria existente ou testes de carga autorizados. Identifique diferenças entre desenvolvimento, WSL e produção.

## 2. Aplicar e validar melhorias

| Evidência | Ação |
| --- | --- |
| Throttling ou saturação de CPU | Ajuste concorrência, gargalo do aplicativo ou limite conforme a capacidade do host. |
| Pressão de memória ou OOM | Investigue consumo do processo, cache, limite efetivo e pressão no host antes de dimensionar a memória. |
| I/O ou bind mount lento | Confirme filesystem, latência e volume de I/O. No WSL, teste mover código usado por ferramentas Linux para o filesystem Linux. Preserve dados persistentes ao alterar mounts. |
| Build lento ou imagem grande | Meça builds frios e quentes. Revise contexto e `.dockerignore`, ordene etapas para reaproveitar cache e use estágios de build conforme o projeto. Confira tamanho e funcionamento da imagem gerada. |

- Edite `Dockerfile`, arquivos Compose ou configuração de aplicação conforme o diagnóstico. Use limites suportados pelo modo e versão em uso e confira o resultado no contêiner iniciado. Preserve volumes, permissões, healthchecks e contratos dos serviços. Prepare rollout gradual e reversão para configurações que recriem contêineres em produção.
- Repita a carga com condições comparáveis. Confira latência, vazão, erros e efeitos sobre serviços dependentes. Registre o resultado e reverta se a mudança degradar a carga e puder ser revertida com segurança.

### Build de imagem: multi-stage, cache e tamanho

- Meça primeiro: registre os tempos de build frio e quente, o tamanho final, o tamanho das camadas (`docker history` ou uma ferramenta de análise de imagem) e o tamanho do contexto de build. Guarde a linha de base para comparar.
- Construa em estágios: compile, instale ferramentas de build e rode testes em um estágio de construção e copie só os artefatos para um estágio final mínimo. Escolha a imagem base pela necessidade (slim ou distroless quando a aplicação permitir) e fixe-a por versão ou digest.
- Ordene as instruções da que menos muda para a que mais muda: copie os manifestos de dependências e instale-as antes de copiar o código, para que alterações no código não invalidem a camada de dependências. Use cache mounts do BuildKit para gerenciadores de pacotes e reúna os comandos relacionados para limpar caches na mesma camada que os criou.
- Mantenha o contexto pequeno com `.dockerignore` (dados do controle de versão, dependências instaladas no host, saída de build, segredos locais). Nunca coloque segredos em argumentos de build, variáveis de ambiente ou camadas; use secret mounts do BuildKit.
- No CI, reaproveite o cache entre execuções com um registro ou o backend de cache do CI e construa para a plataforma de destino. Execute o contêiner como usuário sem privilégios no estágio final, conforme [container-runtime-hardening](../container-runtime-hardening/SKILL.md).
- Verifique se a imagem ainda inicia, passa no healthcheck e contém o que a aplicação precisa (certificados, dados de fuso horário, bibliotecas compartilhadas). Registre o tamanho e o tempo de build antes e depois.

### Otimização de imagens de contêiner por plataforma

- **Revisão.** Levante alvos de build, estágios do Dockerfile, digests das bases, lockfiles, versão do BuildKit, fontes de cache e plataformas exigidas. Em modo somente leitura, use os logs existentes. Diferencie execuções nativas e emuladas e separe o tamanho comprimido das camadas no manifesto de cada plataforma do tamanho local descompactado. Conte os objetos compartilhados uma vez ao estimar a transferência para um registro ou cliente.
- **Diagnóstico do cache.** Em um builder descartável, compare um build frio, uma repetição sem mudanças, uma edição só de código e uma alteração de dependência. Use os logs do BuildKit com `--progress=plain` para localizar a primeira perda inesperada de cache. Um builder novo sem importar caches também isola os volumes de cache. Preserve os builders e caches compartilhados. Confira se edições de código reutilizam a instalação de dependências e se mudanças no lockfile a atualizam.
- **Ajustes e validação.** Restrinja as entradas de cada estágio aos arquivos que ele consome. Separe as gravações em cache externo por alvo, plataforma e nível de confiança. Impeça que tarefas não confiáveis substituam o cache de releases. Confira o manifesto e as dependências de execução de cada alvo, especialmente módulos nativos e bibliotecas compartilhadas. Execute a imagem sem montagens de desenvolvimento e teste uma requisição representativa e o desligamento gradual.
- **Prevenção de regressões.** Registre revisão, plataforma, builder, estado do cache, bytes transferidos, duração do build e resultado do teste básico antes e depois. Compare medições repetidas sob condições equivalentes. Aplique limites acordados por plataforma no CI, informe plataformas indisponíveis e reverta mudanças que prejudiquem o funcionamento.

## 3. Monitorar continuamente

- Reutilize a stack de observabilidade do projeto. Colete métricas por serviço, incluindo disponibilidade, latência, erros e vazão, e por infraestrutura, incluindo saturação, throttling, OOM, reinícios e espaço em disco. Correlacione com métricas de banco ou fila quando fizer parte da carga.
- Configure painéis e alertas com janela, gravidade e destino conforme a política existente. Baseie limiares nos objetivos do serviço ou na linha de base observada. Valide a entrega de alertas pelo fluxo de teste autorizado. Restrinja acesso a métricas e ao daemon Docker.
- Entregue as mudanças, a comparação antes e depois, os critérios de alerta, os passos de reversão e as verificações pendentes por ambiente, reportando achados no esquema mínimo `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para uma API lenta sob carga com histórico de OOM, compare erros e latência com eventos de memória, throttling e capacidade do host antes de ajustar limites. Se um bind mount do Windows agravar a latência no WSL, meça a mudança no ambiente local e verifique separadamente o armazenamento usado em produção. Para uma imagem de 1,4 GB reconstruída do zero a cada commit, mova as ferramentas de build para um estágio de construção, copie os manifestos de dependências antes do código-fonte e compare tamanho e tempo de build antes e depois.

## Skills relacionadas

- [container-runtime-hardening](../container-runtime-hardening/SKILL.md) para permissões em execução, montagens e execução sem privilégios.
- [sbom-and-artifact-provenance](../sbom-and-artifact-provenance/SKILL.md) para procedência e inventário das imagens construídas.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
