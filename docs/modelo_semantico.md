# Modelo Semantico

## Fonte Principal

Tabela analitica inicial no Power BI:

```text
FatoResultadosConformidade
```

Origem:

```text
dbo.VW_ConformidadeResultados
```

Arquivo exportado:

```text
data/exports/conformidade_resultados.csv
```

Observacao: `ConformidadeResultados` foi usado como nome provisorio durante a estruturacao inicial. Para o arquivo `.pbix`, recomenda-se renomear a consulta/tabela para `FatoResultadosConformidade`, explicitando seu papel como fato analitico.

## Granularidade

A granularidade principal esperada e uma linha por resultado analitico de parametro ambiental associado a uma amostra.

Em termos praticos:

```text
Resultado analitico = Amostra + Parametro
```

## Colunas de Analise

O CSV exportado de `dbo.VW_ConformidadeResultados` possui 30 colunas. Para o primeiro ciclo do Power BI, as colunas abaixo formam o conjunto essencial de analise:

- `IdResultado`
- `CodigoAmostra`
- `DataColeta`
- `NomeTipoAmostra`
- `NomePonto`
- `Municipio`
- `Estado`
- `NomeParametro`
- `Categoria`
- `ValorResultado`
- `UnidadeMedida`
- `DataAnalise`
- `ValorMinimo`
- `ValorMaximo`
- `ClassificacaoResultado`
- `PossuiLimiteReferencia`
- `IndicadorNaoConforme`

## Colunas Complementares Disponiveis

As colunas complementares abaixo existem na exportacao e podem ser usadas para rastreabilidade, filtros tecnicos ou evolucao futura do modelo:

- `IdAmostra`
- `HoraColeta`
- `IdTipoAmostra`
- `IdPontoColeta`
- `TipoPonto`
- `IdResponsavel`
- `NomeResponsavel`
- `IdStatus`
- `NomeStatus`
- `IdParametro`
- `MetodoAnalise`
- `IdLimite`
- `ReferenciaNormativa`

## Tipos Esperados no Power BI

| Campo | Tipo esperado | Observacao |
| --- | --- | --- |
| `IdResultado`, `IdAmostra`, `IdTipoAmostra`, `IdPontoColeta`, `IdResponsavel`, `IdStatus`, `IdParametro`, `IdLimite` | Numero inteiro | Identificadores tecnicos. |
| `DataColeta`, `DataAnalise` | Data | Base para filtros, evolucao temporal e ultima coleta. |
| `HoraColeta` | Hora | Uso complementar, nao necessario para KPIs iniciais. |
| `ValorResultado`, `ValorMinimo`, `ValorMaximo` | Numero decimal | Deve respeitar unidade de medida e contexto do parametro. |
| `PossuiLimiteReferencia`, `IndicadorNaoConforme` | Numero inteiro ou booleano | Usados como indicadores binarios. |
| Demais campos textuais | Texto | Usados para filtros, rotulos, segmentacoes e tabelas. |

## Tabelas Auxiliares Iniciais

As views auxiliares podem entrar como tabelas analiticas independentes, sem substituir a tabela principal:

- `ResultadosForaPadrao`
- `RankingParametrosCriticos`
- `EficienciaRemocaoETE`

## Decisao de Modelagem Inicial

Para o primeiro ciclo do dashboard, a modelagem pode iniciar com a view principal como tabela central, complementada por uma `DimData` criada no Power BI.

A `DimData` e recomendada desde o inicio porque a pagina de evolucao temporal depende de filtros por data, ordenacao cronologica, hierarquia de periodo e medidas por contexto temporal.

As demais dimensoes dedicadas devem ser avaliadas apenas quando houver ganho real de clareza, reuso de medidas ou reducao de ambiguidade.

## Tabelas do Primeiro Ciclo

| Tabela | Origem | Papel |
| --- | --- | --- |
| `FatoResultadosConformidade` | `dbo.VW_ConformidadeResultados` / `conformidade_resultados.csv` | Fato analitico principal. |
| `DimData` | Criada no Power BI a partir do calendario | Suporte a filtros e analises temporais. |

## Evolucao Recomendada

Em uma segunda etapa, podem ser avaliadas dimensoes derivadas adicionais:

- `DimParametro`
- `DimPontoMonitoramento`
- `DimTipoAmostra`
- `DimClassificacao`

Essa evolucao deve preservar a regra de ouro do projeto: regras ambientais complexas permanecem no SQL Server; o Power BI organiza, agrega e comunica.
