# Medidas DAX

Este documento registra as medidas previstas para o modelo Power BI. As medidas devem ser mantidas aqui para facilitar revisao tecnica, versionamento e apresentacao em portfolio.

## Medidas Base

```DAX
Total Resultados =
COUNTROWS ( FatoResultadosConformidade )
```

```DAX
Resultados Com Limite =
CALCULATE (
    [Total Resultados],
    FatoResultadosConformidade[PossuiLimiteReferencia] = 1
)
```

```DAX
Resultados Sem Limite =
CALCULATE (
    [Total Resultados],
    FatoResultadosConformidade[ClassificacaoResultado] = "Sem limite de referencia"
)
```

```DAX
Resultados Nao Conformes =
CALCULATE (
    [Total Resultados],
    FatoResultadosConformidade[IndicadorNaoConforme] = 1
)
```

```DAX
Resultados Conformes =
CALCULATE (
    [Total Resultados],
    FatoResultadosConformidade[ClassificacaoResultado] = "Conforme"
)
```

## Medidas Percentuais

```DAX
Taxa Conformidade =
DIVIDE ( [Resultados Conformes], [Resultados Com Limite] )
```

```DAX
Taxa Nao Conformidade =
DIVIDE ( [Resultados Nao Conformes], [Resultados Com Limite] )
```

## Medidas de Apoio

```DAX
Ultima Data Coleta =
MAX ( FatoResultadosConformidade[DataColeta] )
```

```DAX
Parametro Mais Critico =
VAR RankingParametros =
    TOPN (
        1,
        SUMMARIZE (
            FatoResultadosConformidade,
            FatoResultadosConformidade[NomeParametro],
            "QtdNaoConformes", [Resultados Nao Conformes]
        ),
        [QtdNaoConformes],
        DESC,
        FatoResultadosConformidade[NomeParametro],
        ASC
    )
RETURN
    CONCATENATEX (
        RankingParametros,
        FatoResultadosConformidade[NomeParametro],
        ", "
    )
```

```DAX
Ponto Mais Critico =
VAR RankingPontos =
    TOPN (
        1,
        SUMMARIZE (
            FatoResultadosConformidade,
            FatoResultadosConformidade[NomePonto],
            "QtdNaoConformes", [Resultados Nao Conformes]
        ),
        [QtdNaoConformes],
        DESC,
        FatoResultadosConformidade[NomePonto],
        ASC
    )
RETURN
    CONCATENATEX (
        RankingPontos,
        FatoResultadosConformidade[NomePonto],
        ", "
    )
```

## Dimensao de Data

```DAX
DimData =
ADDCOLUMNS (
    CALENDAR (
        MIN ( FatoResultadosConformidade[DataColeta] ),
        MAX ( FatoResultadosConformidade[DataColeta] )
    ),
    "Ano", YEAR ( [Date] ),
    "Mes Numero", MONTH ( [Date] ),
    "Mes", FORMAT ( [Date], "mmmm" ),
    "Ano Mes", FORMAT ( [Date], "yyyy-MM" )
)
```

## Observacoes Tecnicas

- As medidas devem respeitar os filtros de pagina, periodo, parametro, ponto e tipo de amostra.
- A classificacao de conformidade deve vir do SQL Server.
- DAX deve ser usado para agregacao, taxa, ranking visual e formatacao analitica.
- Medidas que recriem limites ambientais devem ser evitadas, salvo decisao tecnica documentada.
- `Resultados Sem Limite` deve permanecer coerente com `PossuiLimiteReferencia = 0`; divergencias futuras devem ser tratadas como alerta de qualidade dos dados.
- `Taxa Conformidade` e `Taxa Nao Conformidade` usam `Resultados Com Limite` como denominador para evitar distorcer percentuais com resultados sem limite cadastrado.
