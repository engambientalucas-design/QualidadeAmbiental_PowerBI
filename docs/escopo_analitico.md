# Escopo Analitico

## Objetivo

Definir o escopo inicial do dashboard `QualidadeAmbiental_PowerBI`, separando claramente o que pertence a camada de dados SQL Server e o que pertence a camada analitica Power BI.

## Papel do Power BI

O Power BI deve atuar como camada de consumo, modelagem semantica, indicadores e storytelling. Ele nao deve substituir as validacoes, regras de conformidade ou integridade ja consolidadas no SQL Server.

## Perguntas de Negocio

- Qual e o nivel geral de conformidade dos resultados ambientais?
- Quais parametros apresentam maior incidencia de nao conformidade?
- Quais pontos de monitoramento concentram mais alertas?
- Existem resultados sem limite de referencia que precisam de atencao tecnica?
- Como os indicadores evoluem ao longo do periodo de coleta?
- A qualidade dos dados permite leitura confiavel dos indicadores?

## Escopo Inicial

- Visao executiva com KPIs consolidados.
- Analise de conformidade ambiental.
- Ranking de parametros criticos.
- Evolucao temporal por data de coleta.
- Analise por ponto de monitoramento.
- Monitoramento de qualidade dos dados.

## Fora do Escopo Inicial

- Edicao ou carga de dados pelo Power BI.
- Regras normativas oficiais ou enquadramento legal real.
- Reimplementacao de regras complexas de conformidade em DAX.
- Pipeline corporativo de producao.
- Autenticacao, deploy, gateway e agendamento em Power BI Service.

## Criterio de Sucesso

O projeto sera considerado bem estruturado quando permitir explicar, com clareza tecnica, a origem dos dados, as regras herdadas do SQL Server, as medidas DAX criadas no BI e o raciocinio visual de cada pagina do dashboard.
