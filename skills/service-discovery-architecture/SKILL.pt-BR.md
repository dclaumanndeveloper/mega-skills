---
name: service-discovery-architecture
description: "Use when service clients need to discover runtime destinations or keep routes current during instance replacement, scaling, or resolver failures. Use ao projetar ou revisar a descoberta de serviços em execução."
---

# Descoberta de serviços em tempo de execução

## Parte 1 — Leitura e diagnóstico

1. Rastreie um cliente desde o nome lógico até a conexão usada em produção. Identifique a fonte oficial de destinos, como DNS da plataforma, registro ou proxy. Mapeie onde resolução, seleção de instância, cache e pool de conexões acontecem. Inclua APIs, workers, gRPC e conexões longas quando aplicáveis.
2. Registre como os destinos entram e saem da rotação. Meça a propagação das mudanças considerando TTL positivo e negativo, cache do runtime, frequência de consulta e tempo de vida das conexões. Defina os limites aceitáveis de descoberta e retirada. Documente como a prontidão da instância e o encerramento gradual afetam esses limites.
3. Defina o comportamento para ausência de destinos prontos, indisponibilidade do resolvedor e registros vencidos. Se houver uso temporário de destinos previamente conhecidos, delimite idade e escopo e preserve os requisitos de identidade e autorização. Em pedidos somente leitura, entregue o mapa, as lacunas e o plano de validação.

## Parte 2 — Implementação e validação

1. Reutilize a descoberta nativa da plataforma se ela atender às garantias exigidas. Configure os clientes com nomes lógicos no escopo correto. Verifique identidade do serviço e TLS independentemente do endereço resolvido. Configure o cliente ou proxy para acompanhar mudanças com limites de consulta e espera, incluindo atualização dos pools e canais persistentes. Teste a vida útil das conexões separadamente do TTL e distribua novas tentativas no tempo para evitar picos de reconexão.
2. Adicione destinos depois da prontidão. Ao retirar uma instância, verifique quando os clientes deixam de enviar novas chamadas, inclusive pelas conexões abertas. Drene chamadas em andamento dentro de um prazo definido. Para fluxos longos que precisem ser retomados, valide o mecanismo de retomada do protocolo ou da aplicação. Reenvie operações com efeitos somente com garantias de idempotência ou após conciliação.
3. Teste em ambiente descartável pelo cliente real. Substitua instâncias e simule cache positivo e negativo desatualizado, atraso na retirada, falha do resolvedor e ausência de destinos prontos. Inclua um canal gRPC persistente quando aplicável. Verifique para onde chamadas novas e existentes foram encaminhadas, quanto tempo levou a convergência e se o cliente rejeitou destinos fora do escopo esperado.
4. Registre erros de resolução, idade dos destinos, falhas de conexão e atrasos de convergência. Documente os critérios de reversão antes de substituir um mecanismo de descoberta. Use `secure-redundant-apis` para disponibilidade da API e `autoscaling-and-capacity-management` para dimensionamento das réplicas.

Entregue o mapa de resolução, as políticas de cache e atualização de conexões, o procedimento de retirada e os resultados dos testes.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para clientes que chamam um serviço escalado dinamicamente, registre as instâncias com verificação de saúde, atualize as rotas quando uma sai e teste o comportamento quando o resolvedor falha.
