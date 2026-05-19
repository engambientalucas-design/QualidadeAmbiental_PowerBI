# Power Query

## Papel no Projeto

O Power Query sera usado como camada de preparacao tecnica dos dados antes da modelagem semantica no Power BI.

Seu papel e:

- importar arquivos exportados do SQL Server;
- promover cabecalhos;
- ajustar tipos de dados;
- validar colunas obrigatorias;
- nomear consultas de forma consistente;
- preparar a tabela fato para o modelo;
- apoiar a criacao futura de dimensoes simples, como `DimData`.

O Power Query nao deve recriar regras complexas de negocio ja tratadas no SQL Server.

## Separacao de Responsabilidades

| Camada | Responsabilidade |
| --- | --- |
| SQL Server | Modelagem relacional, regras de conformidade, views oficiais, staging, auditoria e integridade. |
| Exportacao local | Gerar CSVs a partir das views oficiais. |
| Power Query | Preparar tipos, nomes e estrutura de carga. |
| Modelo semantico | Relacionamentos, tabela fato, dimensoes e medidas. |
| DAX | Agregacoes, KPIs, taxas e apoio visual. |
| Camada visual | Storytelling, filtros, navegacao e comunicacao executiva. |

## Convencoes de Consultas

- Tabela fato principal: `FatoResultadosConformidade`.
- Dimensao de datas: `DimData`.
- Tabelas auxiliares, se carregadas:
  - `AuxResultadosForaPadrao`
  - `AuxRankingParametrosCriticos`
  - `AuxEficienciaRemocaoETE`

## Tratamentos Permitidos

- Alterar tipos de dados.
- Remover linhas completamente vazias.
- Promover primeira linha como cabecalho.
- Renomear consultas.
- Remover colunas tecnicas apenas quando houver justificativa.
- Criar colunas auxiliares simples de apresentacao, quando nao duplicarem regra do SQL Server.

## Tratamentos a Evitar

- Recalcular `ClassificacaoResultado`.
- Recriar regras de limite minimo/maximo.
- Ocultar resultados sem limite de referencia.
- Mesclar arquivos de forma que altere a granularidade sem documentacao.
- Transformar valores ambientais sem considerar unidade de medida.

## Tipos de Dados Recomendados

| Campo | Tipo |
| --- | --- |
| `DataColeta`, `DataAnalise` | Data |
| `HoraColeta` | Hora |
| `ValorResultado`, `ValorMinimo`, `ValorMaximo` | Decimal |
| IDs tecnicos | Numero inteiro |
| `PossuiLimiteReferencia`, `IndicadorNaoConforme` | Numero inteiro ou verdadeiro/falso |
| Campos descritivos | Texto |

## Validacao de Colunas Obrigatorias

Antes de carregar no modelo, validar a existencia de:

- `IdResultado`
- `CodigoAmostra`
- `DataColeta`
- `NomeTipoAmostra`
- `NomePonto`
- `NomeParametro`
- `ValorResultado`
- `ClassificacaoResultado`
- `PossuiLimiteReferencia`
- `IndicadorNaoConforme`

## DimData

`DimData` deve ser criada no Power BI para suportar filtros e analises temporais. A relacao recomendada e:

```text
DimData[Date] -> FatoResultadosConformidade[DataColeta]
```
