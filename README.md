# Dashboard de Qualidade Ambiental - Power BI

Camada analítica em Power BI do projeto `QualidadeAmbiental_SQLServer`, com indicadores de conformidade, parâmetros críticos, pontos de monitoramento, análise temporal e validação técnica de resultados ambientais.

Este projeto apresenta a camada de visualização e análise desenvolvida como continuação direta do projeto `QualidadeAmbiental_SQLServer`.

Enquanto o projeto SQL Server concentra a modelagem relacional, regras de negócio, views oficiais e estruturação dos dados ambientais, este repositório representa a camada de visualização, análise executiva, indicadores DAX e validação técnica em Power BI.

A separação entre os repositórios mantém responsabilidades claras dentro de um ecossistema de dados completo:

- `QualidadeAmbiental_SQLServer`: camada de banco de dados, modelagem relacional, regras de conformidade, views e exportações.
- `QualidadeAmbiental_PowerBI`: camada analítica, tratamento em Power Query, modelo semântico, medidas DAX, dashboards e storytelling.

Fluxo demonstrado:

```text
SQL Server -> Views oficiais/exportações CSV -> Power Query -> Modelo Power BI -> DAX -> Dashboard Executivo
```

## Objetivo

Transformar dados laboratoriais de monitoramento ambiental em um dashboard executivo e técnico, permitindo responder perguntas como:

- Qual é o nível geral de conformidade dos resultados analisados?
- Quantos resultados possuem limite de referência?
- Quantos resultados estão sem limite de referência?
- Quais parâmetros concentram mais não conformidades?
- Quais pontos de monitoramento apresentam maior incidência?
- Como os resultados evoluem ao longo do tempo?
- Quais responsáveis estão associados aos registros?
- Como auditar a classificação de cada resultado?

## Visão Geral do Dashboard

O relatório possui 8 páginas:

1. **Visão Executiva**
2. **Conformidade Ambiental**
3. **Parâmetros Críticos**
4. **Evolução Temporal**
5. **Análise por Parâmetro**
6. **Análise por Ponto**
7. **Análise por Responsável**
8. **Validação Técnica**

A jornada foi desenhada para conduzir o usuário de uma leitura executiva para uma investigação técnica, finalizando com uma base de validação dos resultados.

## Screenshots

### 1. Visão Executiva

![Visão Executiva](assets/screenshots/01_visao_executiva.png)

### 2. Conformidade Ambiental

![Conformidade Ambiental](assets/screenshots/02_conformidade_ambiental.png)

### 3. Parâmetros Críticos

![Parâmetros Críticos](assets/screenshots/03_parametros_criticos.png)

### 4. Evolução Temporal

![Evolução Temporal](assets/screenshots/04_evolucao_temporal.png)

### 5. Análise por Parâmetro

![Análise por Parâmetro](assets/screenshots/05_analise_por_parametro.png)

### 6. Análise por Ponto

![Análise por Ponto](assets/screenshots/06_analise_por_ponto.png)

### 7. Análise por Responsável

![Análise por Responsável](assets/screenshots/07_analise_por_responsavel.png)

### 8. Validação Técnica

![Validação Técnica](assets/screenshots/08_validacao_tecnica.png)

## Arquitetura Analítica

Fonte analítica principal:

```text
dbo.VW_ConformidadeResultados
```

Tabela fato no Power BI:

```text
FatoResultadosConformidade
```

Dimensão temporal:

```text
DimData
```

Relacionamento validado:

```text
DimData[Date] -> FatoResultadosConformidade[DataColeta]
```

Configuração do relacionamento:

- Cardinalidade: muitos para um.
- Direção de filtro cruzado: única.
- Relacionamento: ativo.

## Indicadores Principais

- Total de resultados
- Resultados com limite
- Resultados sem limite
- Resultados conformes
- Resultados não conformes
- Taxa de conformidade
- Taxa de não conformidade
- Parâmetros críticos
- Pontos afetados
- Última data de coleta

Definições de governança:

- **Parâmetros Críticos**: parâmetros com ocorrência de não conformidade no contexto filtrado do relatório.
- **Pontos Afetados**: pontos de monitoramento com pelo menos uma não conformidade no contexto filtrado do relatório.
- **Resultados com Limite**: resultados que possuem limite mínimo ou máximo aplicável.
- **Resultados sem Limite**: resultados sem limite de referência cadastrado, tratados como limitação interpretativa e não como erro automático.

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

As medidas versionadas estão disponíveis em:

```text
powerbi/dax/medidas_base.dax
```

## Decisões Técnicas

- O SQL Server permanece como fonte oficial das regras e classificações ambientais.
- O Power BI não reimplementa regras complexas de conformidade; ele agrega, organiza e comunica os resultados.
- A tabela principal foi modelada como `FatoResultadosConformidade`.
- A dimensão `DimData` foi criada para suportar filtros e análises temporais.
- Os indicadores refletem o contexto de filtros e seleções aplicadas na página.
- A página `Validação Técnica` foi criada para rastrear a classificação de cada resultado.

Mais detalhes estão documentados em:

```text
docs/decisoes_tecnicas.md
docs/modelo_semantico.md
docs/blueprint_relatorio.md
```

## Validação Técnica

A página `Validação Técnica` foi incluída para permitir auditoria dos resultados. Ela apresenta campos como:

- Data da coleta
- Tipo de amostra
- Ponto de monitoramento
- Parâmetro
- Valor do resultado
- Unidade de medida
- Limites mínimo e máximo
- Classificação do resultado
- Indicador de não conformidade
- Indicador de limite de referência

Essa página ajuda a explicar por que um resultado foi classificado como conforme, não conforme ou sem limite de referência.

## Limitações do Projeto

- Os dados e limites utilizados possuem finalidade didática.
- Os limites de referência não substituem enquadramento legal ou normativo oficial.
- Resultados sem limite de referência não são tratados como erro; eles representam uma limitação interpretativa.
- A análise por responsável representa rastreabilidade operacional dos registros e não atribuição direta de causa.
- Os arquivos CSV exportados não são versionados no repositório público.

## Estrutura do Repositório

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

1. Baixe ou clone este repositório.
2. Abra o arquivo abaixo no Power BI Desktop:

```text
QualidadeAmbiental_Dashboard.pbix
```

3. Caso queira atualizar os dados localmente, configure as variáveis de ambiente com base em `.env.example` e execute:

```powershell
python .\scripts\exportar_views_powerbi.py --auth windows
```

Os arquivos exportados são gerados em:

```text
data/exports/
```

## Tecnologias Utilizadas

- Power BI Desktop
- Power Query
- DAX
- SQL Server
- Modelagem analítica
- Governança de indicadores
- Storytelling com dados
- Validação técnica
- Python
- pyodbc
- Git

## Status do Projeto

```text
Versão de portfólio concluída.
```

O projeto está pronto para publicação como case de Business Intelligence, com foco em modelagem analítica, governança de indicadores, storytelling e validação técnica.
