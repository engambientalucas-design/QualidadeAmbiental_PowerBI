# Plano de Paginas

Este documento registra a estrutura analitica atual do dashboard `QualidadeAmbiental_Dashboard.pbix`, ja revisada para a fase de estetica avancada e preparacao de portfolio.

## Jornada Analitica

A navegacao segue uma progressao de leitura:

1. Visao geral executiva.
2. Entendimento da conformidade.
3. Priorizacao de criticidade.
4. Analise temporal.
5. Investigacao por parametro.
6. Investigacao por ponto.
7. Rastreabilidade por responsavel.
8. Validacao tecnica dos resultados.

## 1. Visao Executiva

Objetivo: apresentar o panorama geral da qualidade ambiental monitorada.

Publico principal: executivo.

Elementos principais:

- Total de resultados.
- Resultados com limite.
- Resultados sem limite.
- Resultados conformes.
- Resultados nao conformes.
- Taxa de conformidade.
- Taxa de nao conformidade.
- Ultima data de coleta.
- Distribuicao por classificacao.
- Ranking resumido de parametros criticos.
- Ranking resumido de pontos afetados.

Cuidados:

- Os indicadores refletem filtros e selecoes aplicadas na pagina.
- A leitura deve permanecer simples, sem excesso de detalhes laboratoriais.

## 2. Conformidade Ambiental

Objetivo: detalhar a distribuicao dos resultados por classificacao de conformidade.

Publico principal: executivo e tecnico.

Elementos principais:

- Resultados com limite.
- Resultados conformes.
- Resultados nao conformes.
- Resultados sem limite.
- Distribuicao por tipo de amostra.
- Distribuicao por ponto de monitoramento.
- Tabela de resultados com classificacao.

Cuidados:

- A classificacao vem da camada SQL Server.
- O Power BI nao deve recalcular a regra ambiental.

## 3. Parametros Criticos

Objetivo: identificar parametros com incidencia relevante de nao conformidade.

Publico principal: tecnico.

Elementos principais:

- Resultados nao conformes.
- Parametros criticos.
- Pontos afetados.
- Ultima data de coleta.
- Ranking de parametros por nao conformidade.
- Cruzamento entre parametro e ponto.
- Tabela de apoio para investigacao.

Definicao de governanca:

`Parametros Criticos` representa parametros com ocorrencia de nao conformidade no contexto filtrado do relatorio. O termo foi mantido por decisao de governanca do projeto.

Cuidados:

- Evitar comparar valores brutos entre parametros com unidades diferentes.
- Priorizar contagem, taxa e classificacao.

## 4. Evolucao Temporal

Objetivo: avaliar o comportamento dos resultados ao longo das coletas.

Publico principal: executivo e tecnico.

Elementos principais:

- Total de resultados.
- Resultados nao conformes.
- Taxa de conformidade.
- Ultima data de coleta.
- Evolucao do total de resultados.
- Evolucao das nao conformidades.
- Distribuicao temporal por classificacao.

Cuidados:

- Usar `DimData[Date]` em segmentadores e eixos temporais.
- Usar `DataColeta` na fato apenas como campo de detalhe quando necessario.

## 5. Analise por Parametro

Objetivo: permitir investigacao detalhada por parametro ambiental.

Publico principal: tecnico.

Elementos principais:

- Total de resultados no contexto.
- Resultados nao conformes no contexto.
- Parametros criticos no contexto.
- Taxa de nao conformidade.
- Ranking por parametro.
- Distribuicao por classificacao.
- Tabela de detalhe.

Cuidados:

- Valores laboratoriais devem ser exibidos sem agregacao indevida.
- Unidade de medida deve estar visivel quando houver valor laboratorial.

## 6. Analise por Ponto

Objetivo: comparar pontos de monitoramento e localizar concentracao de desvios.

Publico principal: tecnico e operacional.

Elementos principais:

- Total de resultados no contexto.
- Resultados nao conformes no contexto.
- Pontos afetados.
- Taxa de nao conformidade.
- Ranking de pontos.
- Distribuicao por parametro.
- Tabela de detalhe por ponto.

Definicao de governanca:

`Pontos Afetados` representa pontos de monitoramento com pelo menos uma nao conformidade no contexto filtrado do relatorio. O termo foi mantido por decisao de governanca do projeto.

Cuidados:

- Nao criar mapa sem coordenadas confiaveis.
- Evitar inferencia geografica se o dado disponivel for apenas textual.

## 7. Analise por Responsavel

Objetivo: oferecer rastreabilidade operacional por responsavel associado ao registro.

Publico principal: tecnico e auditoria interna.

Elementos principais:

- Total de resultados no contexto.
- Resultados nao conformes no contexto.
- Taxa de nao conformidade.
- Ultima data de coleta.
- Resultados por responsavel.
- Nao conformidades por responsavel.
- Tabela de rastreabilidade.

Cuidados:

- A pagina nao deve ser interpretada como atribuicao de culpa.
- A leitura correta e rastreabilidade operacional dos registros.

Texto recomendado:

```text
A analise por responsavel representa rastreabilidade operacional dos registros e nao atribui causa direta as nao conformidades.
```

## 8. Validacao Tecnica

Objetivo: permitir auditoria e conferencia da classificacao dos resultados.

Publico principal: tecnico, auditoria e avaliadores de portfolio.

Campos recomendados:

- `IdResultado`
- `CodigoAmostra`
- `DataColeta`
- `DataAnalise`
- `NomeTipoAmostra`
- `NomePonto`
- `NomeParametro`
- `ValorResultado`
- `UnidadeMedida`
- `ValorMinimo`
- `ValorMaximo`
- `ReferenciaNormativa`
- `MetodoAnalise`
- `ClassificacaoResultado`
- `PossuiLimiteReferencia`
- `IndicadorNaoConforme`
- `NomeResponsavel`

Cuidados:

- Valores laboratoriais e identificadores devem ser exibidos como detalhe, sem soma indevida.
- A pagina deve explicar por que um resultado foi classificado como conforme, nao conforme ou sem limite de referencia.

Texto recomendado:

```text
Os limites utilizados neste dashboard possuem finalidade didatica no contexto do projeto e nao substituem enquadramento legal ou normativo oficial.
```
