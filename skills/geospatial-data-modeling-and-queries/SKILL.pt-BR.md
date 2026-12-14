---
name: geospatial-data-modeling-and-queries
description: "Use when storing or querying points, polygons, distances, or service areas. Use ao modelar dados geoespaciais ou validar buscas por proximidade e pertencimento a áreas."
---

# Modelagem e consultas geoespaciais

## Parte 1 — Leitura e diagnóstico

1. Escolha uma consulta piloto. Inventarie origem, sistema de referência de coordenadas (CRS), ordem dos eixos, precisão, unidades e cobertura dos dados. Confirme as convenções de cada formato. Em GeoJSON, por exemplo, a ordem é longitude e latitude. Use pontos de referência conhecidos para detectar eixos invertidos mesmo quando os dois valores estiverem dentro dos intervalos válidos.
2. Defina o significado de cada operação. Para raio, documente unidade, precisão e inclusão do limite. Para áreas, defina como tratar bordas, buracos e áreas sobrepostas. Diferencie distância em linha reta de distância por rota quando ambas forem possíveis no produto.
3. Avalie tipos espaciais, disponibilidade de índices e o CRS adequado ao alcance da consulta. Planeje o tratamento de geometrias inválidas, CRS desconhecido e coordenadas fora da cobertura. Documente restrições de acesso a localizações sensíveis. Em modo somente leitura, entregue o diagnóstico e o plano de teste.

## Parte 2 — Implementação e validação

1. Valide as entradas e declare o CRS de origem apenas quando conhecido. Transforme coordenadas com a operação adequada antes de consultar ou gravar. Diferencie atribuir um identificador de CRS de transformar os valores. Valide tipo, faixa, geometrias vazias, topologia e cobertura. Isole entradas duvidosas e revise o impacto de qualquer reparo.
2. Use cálculo geodésico ou uma projeção adequada à região e à margem de erro aceita. Confira unidades e predicados na documentação do motor. No PostGIS, por exemplo, `ST_DWithin` sobre `geography` usa metros. Para incluir a borda de uma área, use um predicado de cobertura compatível, como `ST_Covers`, quando essa for a regra.
3. Configure o índice que corresponda ao tipo e à expressão consultados. Confira o plano com volume e seletividade representativos. Use um predicado que possa aproveitar o índice e confirme o resultado exato quando a busca inicial for aproximada. Evite transformar a coluna indexada durante o filtro sem um índice adequado à expressão.
4. Teste distâncias conhecidas, pontos no limite, dentro de buracos e fora da cobertura, eixos invertidos, CRS incorreto e polígonos inválidos. Inclua polos ou antimeridiano quando fizerem parte do alcance. Compare os resultados com uma referência e meça desempenho. Use `database-performance-optimization` para aprofundar o plano e `data-quality-validation` para automatizar verificações recorrentes.

Entregue o esquema e as convenções de coordenadas, a consulta piloto ou proposta, as regras de fronteira e os resultados funcionais e de desempenho.

Em revisão ou auditoria completa, entregue o relatório em `.md` e `.pdf` mesmo em modo somente leitura. Siga project-review-router quando disponível. Em instalação isolada, renderize o Markdown localmente com resumo, severidade, evidências, ações e limites. Confira os dois arquivos e informe qualquer falha de geração.

### Exemplo

Para buscar lojas em até 5 km, armazene coordenadas em um tipo geográfico com índice espacial, confirme a ordem longitude e latitude do GeoJSON, calcule a distância em metros e não em graus e teste com um ponto no limite e com uma loja fora da cobertura.

Consulte [address-validation-and-geocoding](../address-validation-and-geocoding/SKILL.md).

Em instalação parcial, aplique as verificações equivalentes e registre as pendências.
