---
name: package-manager-development
description: "Use when building a package manager with dependency resolution, registry clients, lockfiles and offline installation. Use para desenvolver gerenciadores de pacotes com resolução de versões, dependências transitivas, registros e instalação offline."
---

# Desenvolvimento de gerenciadores de pacotes

## Parte 1 — Análise e planejamento

1. Identifique limites dos pacotes, runtime, compilador, consumidores da CLI, protocolos dos registros e domínios de confiança. Diferencie dependências diretas solicitadas das versões exatas resolvidas.
2. Especifique esquema do manifesto, versões, pré-lançamentos, filtros de plataforma, versões duplicadas, dependências opcionais e política de ciclos. Defina ordenação determinística e diagnósticos de conflitos.
3. Planeje identidades imutáveis, registro responsável por cada namespace, autenticação, formato do lockfile, integridade e retenção do cache.
4. Defina instalação, restauração com versões fixas, atualização, remoção e operação offline. Planeje concorrência, reversão e testes em ambientes vazios.

Em **modo somente leitura**, preserve manifestos, lockfiles e caches e grave apenas relatórios. Registre `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`.

## Parte 2 — Implementação e testes

1. Valide manifestos e resolva restrições transitivas. Reavalie escolhas em caso de conflito, limite a busca e informe requisitos incompatíveis. Preserve versões fixadas durante a restauração.
2. Use HTTPS autenticado para fontes privadas. Restrinja credenciais a origens confiáveis, rejeite redirecionamentos e omita segredos dos logs. Nunca busque automaticamente nomes privados em registros públicos.
3. Confira os bytes dos pacotes contra metadados confiáveis e resumos do lockfile. Armazene por conteúdo e rejeite caminhos inseguros ao extrair arquivos. Desative scripts de instalação salvo necessidade explícita e execução isolada.
4. Prepare a instalação, compile na ordem das dependências e publique o lockfile atomicamente após sucesso. Remova pacotes inalcançáveis do estado ativo e mantenha dependências compartilhadas.
5. Teste resolução determinística, conflitos, ciclos, atualizações, downloads corrompidos, instalações sem cache e offline, remoção e recuperação. Compare saídas instaladas e módulos recompilados.

## Referência executável

Mantenha as skills de compilador e compilação incremental ao lado desta. Em `scripts/` com Python 3.10+, rode `python3 -B test_manager.py`. Use `python3 -B manager.py` seguido de `add answer@^1.0.0`, `install --offline`, `update` ou `remove answer`, nessa ordem.
O exemplo aceita um gravador e guarda requisitos diretos e pacotes resolvidos em .mega/mega.lock.json. Add e update resolvem todo o grafo. Install restaura o estado fixado. A remoção mantém os bytes em cache. Aceita versões estáveis X.Y.Z e intervalos com ^, com uma versão por nome.
Use o formato de registry.json em arquivo local ou URL HTTPS confiável indicada por --registry. Acrescente --private apenas para URL confiável e forneça MEGA_REGISTRY_TOKEN pelo ambiente. A confiança nos hashes iniciais depende do registro. O exemplo compila expressões inteiras e não executa scripts de pacotes.

## Entrega

Entregue comandos da CLI, esquemas do registro e lockfile, regras de resolução, evidências de instalação e limites. Em revisão ou auditoria completa, gere relatórios técnicos em `.md` e `.pdf` seguindo project-review-router. Em instalação parcial, instale as duas dependências ou adapte a interface de compilação. Renderize o Markdown em PDF com resumo, evidências, severidade, ações e limites.

### Exemplo

Instale answer e confira o resultado 42 com base 1.1.0. Restaure offline e confirme que nenhum módulo recompilou. Tente adicionar base@2.0.0 e confirme que o lockfile anterior foi preservado.

## Skills relacionadas

- [incremental-compilation-and-cache](../incremental-compilation-and-cache/SKILL.md)
- [compiler-and-transpiler-development](../compiler-and-transpiler-development/SKILL.md)
- [dependency-update-automation](../dependency-update-automation/SKILL.md)
- [project-review-router](../project-review-router/SKILL.md)
- [package-registry-development](../package-registry-development/SKILL.md)
- [toolchain-and-version-manager-development](../toolchain-and-version-manager-development/SKILL.md)
