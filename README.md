# Dashboard de Qualidade Ambiental - Power BI

Projeto de Business Intelligence em Power BI para monitoramento de qualidade ambiental, com foco em resultados laboratoriais, conformidade, nao conformidades, parametros criticos, pontos de monitoramento, responsaveis e validacao tecnica.

Este projeto faz parte de um case de portfolio e representa a camada analitica de uma solucao maior baseada em SQL Server.

## Objetivo

Transformar dados laboratoriais de monitoramento ambiental em um dashboard executivo e tecnico, permitindo responder perguntas como:

- Qual e o nivel geral de conformidade dos resultados analisados?
- Quantos resultados possuem limite de referencia?
- Quantos resultados estao sem limite de referencia?
- Quais parametros concentram mais nao conformidades?
- Quais pontos de monitoramento apresentam maior incidencia?
- Como os resultados evoluem ao longo do tempo?
- Quais responsaveis estao associados aos registros?
- Como auditar a classificacao de cada resultado?

## Visao Geral do Dashboard

O relatorio possui 8 paginas:

1. **Visao Executiva**
2. **Conformidade Ambiental**
3. **Parametros Criticos**
4. **Evolucao Temporal**
5. **Analise por Parametro**
6. **Analise por Ponto**
7. **Analise por Responsavel**
8. **Validacao Tecnica**

A jornada foi desenhada para conduzir o usuario de uma leitura executiva para uma investigacao tecnica, finalizando com uma base de validacao dos resultados.

## Screenshots

### 1. Visao Executiva

![Visao Executiva](assets/screenshots/01_visao_executiva.png)

### 2. Conformidade Ambiental

![Conformidade Ambiental](assets/screenshots/02_conformidade_ambiental.png)

### 3. Parametros Criticos

![Parametros Criticos](assets/screenshots/03_parametros_criticos.png)

### 4. Evolucao Temporal

![Evolucao Temporal](assets/screenshots/04_evolucao_temporal.png)

### 5. Analise por Parametro

![Analise por Parametro](assets/screenshots/05_analise_por_parametro.png)

### 6. Analise por Ponto

![Analise por Ponto](assets/screenshots/06_analise_por_ponto.png)

### 7. Analise por Responsavel

![Analise por Responsavel](assets/screenshots/07_analise_por_responsavel.png)

### 8. Validacao Tecnica

![Validacao Tecnica](assets/screenshots/08_validacao_tecnica.png)

## Arquitetura Analitica

Fonte analitica principal:

```text
dbo.VW_ConformidadeResultados
```

Tabela fato no Power BI:

```text
FatoResultadosConformidade
```

Dimensao temporal:

```text
DimData
```

Relacionamento validado:

```text
DimData[Date] -> FatoResultadosConformidade[DataColeta]
```

Configuracao do relacionamento:

- Cardinalidade: muitos para um.
- Direcao de filtro cruzado: unica.
- Relacionamento: ativo.

## Indicadores Principais

- Total de resultados
- Resultados com limite
- Resultados sem limite
- Resultados conformes
- Resultados nao conformes
- Taxa de conformidade
- Taxa de nao conformidade
- Parametros criticos
- Pontos afetados
- Ultima data de coleta

Definicoes de governanca:

- **Parametros Criticos**: parametros com ocorrencia de nao conformidade no contexto filtrado do relatorio.
- **Pontos Afetados**: pontos de monitoramento com pelo menos uma nao conformidade no contexto filtrado do relatorio.
- **Resultados com Limite**: resultados que possuem limite minimo ou maximo aplicavel.
- **Resultados sem Limite**: resultados sem limite de referencia cadastrado, tratados como limitacao interpretativa e nao como erro automatico.

## Exemplos de Medidas DAX

```DAX
Total Resultados =
COUNTROWS ( FatoResultadosConformidade )
```

```DAX
Resultados Nao Conformes =
CALCULATE (
    [Total Resultados],
    FatoResultadosConformidade[IndicadorNaoConforme] = 1
)
```

```DAX
Taxa Conformidade =
DIVIDE ( [Resultados Conformes], [Resultados Com Limite] )
```

```DAX
Parametros Criticos =
CALCULATE (
    DISTINCTCOUNT ( FatoResultadosConformidade[NomeParametro] ),
    FatoResultadosConformidade[IndicadorNaoConforme] = 1
)
```

```DAX
Pontos Afetados =
CALCULATE (
    DISTINCTCOUNT ( FatoResultadosConformidade[NomePonto] ),
    FatoResultadosConformidade[IndicadorNaoConforme] = 1
)
```

As medidas versionadas estao disponiveis em:

```text
powerbi/dax/medidas_base.dax
```

## Decisoes Tecnicas

- O SQL Server permanece como fonte oficial das regras e classificacoes ambientais.
- O Power BI nao reimplementa regras complexas de conformidade; ele agrega, organiza e comunica os resultados.
- A tabela principal foi modelada como `FatoResultadosConformidade`.
- A dimensao `DimData` foi criada para suportar filtros e analises temporais.
- Os indicadores refletem o contexto de filtros e selecoes aplicadas na pagina.
- A pagina `Validacao Tecnica` foi criada para rastrear a classificacao de cada resultado.

Mais detalhes estao documentados em:

```text
docs/decisoes_tecnicas.md
docs/modelo_semantico.md
docs/blueprint_relatorio.md
```

## Validacao Tecnica

A pagina `Validacao Tecnica` foi incluida para permitir auditoria dos resultados. Ela apresenta campos como:

- Data da coleta
- Tipo de amostra
- Ponto de monitoramento
- Parametro
- Valor do resultado
- Unidade de medida
- Limites minimo e maximo
- Classificacao do resultado
- Indicador de nao conformidade
- Indicador de limite de referencia

Essa pagina ajuda a explicar por que um resultado foi classificado como conforme, nao conforme ou sem limite de referencia.

## Limitacoes do Projeto

- Os dados e limites utilizados possuem finalidade didatica.
- Os limites de referencia nao substituem enquadramento legal ou normativo oficial.
- Resultados sem limite de referencia nao sao tratados como erro; eles representam uma limitacao interpretativa.
- A analise por responsavel representa rastreabilidade operacional dos registros e nao atribuicao direta de causa.
- Os arquivos CSV exportados nao sao versionados no repositorio publico.

## Estrutura do Repositorio

```text
QualidadeAmbiental_PowerBI/
|-- assets/
|   |-- README.md
|   `-- screenshots/
|-- data/
|   `-- exports/
|       |-- .gitkeep
|       `-- README.md
|-- docs/
|   |-- blueprint_relatorio.md
|   |-- decisoes_tecnicas.md
|   |-- dicionario_bi.md
|   |-- escopo_analitico.md
|   |-- medidas_dax.md
|   |-- modelo_semantico.md
|   |-- plano_paginas.md
|   `-- storytelling.md
|-- powerbi/
|   |-- README.md
|   |-- dax/
|   |   |-- README.md
|   |   `-- medidas_base.dax
|   `-- powerquery/
|       |-- README.md
|       `-- importacao_csv.md
|-- scripts/
|   `-- exportar_views_powerbi.py
|-- .env.example
|-- .gitignore
|-- CHANGELOG.md
|-- QualidadeAmbiental_Dashboard.pbix
|-- README.md
`-- requirements.txt
```

## Como Abrir o Projeto

1. Baixe ou clone este repositorio.
2. Abra o arquivo abaixo no Power BI Desktop:

```text
QualidadeAmbiental_Dashboard.pbix
```

3. Caso queira atualizar os dados localmente, configure as variaveis de ambiente com base em `.env.example` e execute:

```powershell
python .\scripts\exportar_views_powerbi.py --auth windows
```

Os arquivos exportados sao gerados em:

```text
data/exports/
```

## Tecnologias Utilizadas

- Power BI Desktop
- DAX
- Power Query
- SQL Server
- Python
- pyodbc
- Git

## Status do Projeto

```text
Versao portfolio concluida.
```

O projeto esta pronto para publicacao como case de Business Intelligence, com foco em modelagem analitica, governanca de indicadores, storytelling e validacao tecnica.
