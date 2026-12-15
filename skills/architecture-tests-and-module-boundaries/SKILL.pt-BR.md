---
name: architecture-tests-and-module-boundaries
description: "Use when auditing or enforcing module boundaries in modular monoliths or multi-service monorepos, or detecting architecture drift from C4 diagrams, code and OpenTelemetry traces. Use ao mapear dependências, automatizar testes de arquitetura no CI e detectar desvios arquiteturais com traces."
---

# Testes de arquitetura e fronteiras entre módulos

## Parte 1 — Leitura e planejamento

1. Leia as decisões arquiteturais, manifests, configurações de build e pontos de entrada. Mapeie módulos, serviços, bibliotecas compartilhadas e interfaces públicas. Identifique dependências diretas e transitivas relevantes.
2. Defina as dependências permitidas, a direção entre camadas, quais interfaces podem ser consumidas e quando ciclos são proibidos. Em monorepos, mapeie também os contratos publicados entre serviços e as dependências de código gerado.
3. Compare as regras com o grafo atual. Registre cada violação com origem, destino e regra. Identifique dependências dinâmicas, configuração de runtime e outras relações que a análise estática pode deixar de observar.
4. Para detectar desvios arquiteturais, extraia dos diagramas C4 e das decisões aprovadas (ADRs) as relações esperadas e proibidas. Registre versão, ambiente e exceções vigentes. Normalize os nomes de módulos, serviços, tópicos e bancos pelo catálogo. Trate omissões no diagrama como pontos a confirmar.
5. Compare três visões da mesma versão implantada: arquitetura declarada, dependências do código e relações observadas em traces do OpenTelemetry. Distinga importação de código, chamada direta, mensagem e acesso a dados. Registre origem, destino, tipo, regra, responsável e evidência sanitizada. Indique janela, amostragem e lacunas de instrumentação. A ausência de traces não prova ausência de uso.

Em **modo somente leitura**, entregue a matriz de dependências, o plano de adoção e os achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Encerre após o relatório sem alterar código, pipelines ou alertas.

## Parte 2 — Implementação e testes

1. Reutilize o runner ou analisador da stack, como ArchUnit ou dependency-cruiser. Resolva imports e aliases com a configuração real do build. Cubra as fontes de produção e defina regras próprias para testes e código gerado quando necessário.
2. Em monólitos modulares, verifique ciclos, direção entre camadas e acessos diretos a implementações internas. Em monorepos com serviços, verifique que cada consumidor usa contratos ou pacotes públicos e que as bibliotecas compartilhadas respeitam as dependências permitidas.
3. Quando houver violações legadas, registre uma referência por regra, origem e destino com justificativa, responsável e prazo. Configure o CI para identificar violações novas mesmo quando a quantidade total permanece igual. Remova registros resolvidos ao corrigir as violações.
4. Teste um exemplo permitido e um proibido para cada regra prioritária. Confira que a análise resolve aliases e detecta ciclos e dependências indiretas no escopo definido. Combine análise estática com testes de integração ou evidências operacionais para regras que dependam do runtime.
5. Execute as verificações localmente e no CI quando disponível. Entregue a configuração, os resultados, as exceções registradas e as instruções para reproduzir cada falha.

### Detecção contínua de desvios arquiteturais

1. Versione as regras e o mapeamento de identidades. Na integração contínua, compare cada mudança com a referência aprovada usando testes reproduzíveis. Bloqueie novas violações confirmadas. Sinalize relações desconhecidas e exceções vencidas para revisão.
2. Após cada deploy e em intervalos regulares, derive relações entre serviços a partir de spans correlacionados de cliente e servidor. Para mensagens, use vínculos e destinos verificados. Para bancos, confirme o destino e seu proprietário. Separe versões simultâneas e exclua sondas e proxies da contagem de chamadas de negócio.
3. Agrupe alertas por regra, origem, destino, tipo e ambiente. Informe ao responsável a versão, primeira e última ocorrência, evidência mínima e ação recomendada. Monitore falhas de coleta separadamente. Evite incluir consultas SQL, dados pessoais ou segredos.
4. Corrija dependências proibidas pela interface autorizada. Quando a mudança for intencional, obtenha a aprovação da decisão antes de atualizar a referência. Teste com traces sintéticos uma chamada permitida, acesso direto proibido, serviço renomeado e amostragem incompleta. Verifique a deduplicação dos alertas e confirme a correção com um teste de regressão e nova observação do fluxo.

Por exemplo, se pagamentos consultar diretamente o banco de pedidos contra uma regra explícita, substitua a consulta pela API de pedidos. Confirme que o teste detecta o acesso antigo e aceita o novo caminho.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Em um monólito modular, declare que o módulo de faturamento só pode depender da interface pública de pedidos, escreva um teste de arquitetura que falha ao importar classes internas, registre as violações atuais como linha de base e passe a bloquear no CI apenas as novas.

## Skills relacionadas

- [architecture-documentation-and-decisions](../architecture-documentation-and-decisions/SKILL.md) para diagramas C4 e ADRs.
- [service-catalog-and-ownership](../service-catalog-and-ownership/SKILL.md) para identidades e responsáveis.
- [microservices-observability](../microservices-observability/SKILL.md) para instrumentação e alertas.
- [incremental-legacy-modernization](../incremental-legacy-modernization/SKILL.md) para migrar módulos e serviços gradualmente.
- [monorepo-build-and-ci](../monorepo-build-and-ci/SKILL.md) para mapear builds e dependências em monorepos.
- [modular-monolith-design](../modular-monolith-design/SKILL.md) para desenhar os módulos cujas fronteiras essas regras protegem.

Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
