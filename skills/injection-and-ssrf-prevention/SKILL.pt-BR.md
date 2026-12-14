---
name: injection-and-ssrf-prevention
description: "Use when auditing or hardening input handling against SQL, NoSQL, OS command, template and header injection, XSS, path traversal, unsafe deserialization, and server-side request forgery. Use para auditar e proteger o tratamento de entradas contra injeções, XSS, path traversal, desserialização insegura e SSRF."
---

# Prevenção de injeção e SSRF

## Parte 1 — Leitura e diagnóstico

1. Inventarie as entradas que cruzam uma fronteira de confiança: parâmetros, corpos, cabeçalhos, cookies, arquivos, mensagens de fila, webhooks recebidos e dados lidos de outros sistemas. Para cada uma, trace o caminho até os destinos sensíveis: consultas a bancos, comandos do sistema, motores de template, caminhos de arquivo, desserializadores, HTML renderizado e clientes HTTP do servidor.
2. Classifique cada destino pela técnica de proteção adequada. Consultas e comandos pedem parametrização ou listas fechadas de argumentos. HTML pede codificação conforme o contexto de saída. Caminhos pedem resolução e confinamento a um diretório base. Desserialização pede formatos de dados sem tipos arbitrários. Chamadas a URLs fornecidas pelo usuário pedem validação do destino resolvido.
3. Localize validações apenas no cliente, filtros por lista de bloqueio, concatenação de strings em consultas ou comandos, `eval` e equivalentes, desserializadores nativos sobre dados externos e clientes HTTP que seguem redirecionamentos. Em SSRF, verifique se o destino é checado depois da resolução de DNS e a cada redirecionamento, e se o servidor alcança metadados de nuvem, loopback, redes privadas e serviços internos.

Em **modo somente leitura**, entregue a matriz `entrada | destino sensível | controle existente | lacuna` e registre os achados em `Severidade | Origem | Evidência | Aplicabilidade/Estado | Ação recomendada`. Marque como `Pendente de verificação` o que depender de execução em ambiente autorizado.

## Parte 2 — Implementação e validação

1. Aplique o controle no ponto de uso, no servidor e em todos os caminhos que chegam ao destino, inclusive workers e rotas administrativas. Use consultas parametrizadas, ORMs sem fragmentos concatenados, execução de processos sem shell com argumentos separados e codificação de saída da biblioteca do framework. Trate validação de formato como defesa complementar.
2. Para arquivos, resolva o caminho final, confine-o ao diretório base e recuse links simbólicos e nomes recebidos como caminho. Para desserialização, troque formatos que instanciam tipos arbitrários por esquemas de dados validados. Para templates, evite montar o template com entrada externa.
3. Para SSRF, prefira uma lista de destinos permitidos. Quando o destino for livre, resolva o nome, valide o IP final contra faixas privadas, de loopback, link-local e de metadados, conecte-se ao IP validado e revalide cada redirecionamento. Limite protocolos, portas, tamanho e tempo da resposta e exija que o egress de rede reforce a mesma regra.
4. Valide com cargas inofensivas e dados sintéticos em ambiente isolado. Cubra variações de codificação, encadeamento de redirecionamentos, nomes que resolvem para endereços internos, caminhos relativos e conteúdo legítimo com caracteres especiais. Confirme que entradas recusadas não geram consulta, comando, leitura de arquivo nem requisição externa, e que fluxos legítimos continuam funcionando.
5. Transforme cada caso confirmado em teste de regressão e registre tentativas bloqueadas sem armazenar a carga completa nem dados pessoais. Atue sobre sistemas reais ou de terceiros somente com autorização do dono do escopo.

## Entrega

Entregue a matriz de entradas e destinos, os controles aplicados, os testes de regressão e as evidências de bloqueio e de fluxo legítimo. Marque destinos, rotas e integrações ainda não verificados.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Em um endpoint que baixa uma imagem a partir de uma URL informada, resolva o nome, recuse IPs privados e de metadados, conecte-se ao IP validado e revalide cada redirecionamento. Teste com um nome que resolve para loopback e com um redirecionamento para um endereço interno, e confirme que a imagem legítima continua sendo baixada.

Consulte `../cybersecurity-review/SKILL.md` para a revisão geral e `../cybersecurity-remediation/SKILL.md` para corrigir achados confirmados. Use `../browser-security-headers/SKILL.md` para CSP e `../outbound-webhook-architecture/SKILL.md` para destinos de webhooks de saída. Em instalação parcial, aplique as verificações mínimas equivalentes e registre o que ficou pendente.
