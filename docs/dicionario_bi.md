# Dicionario BI

## Objetivo

Documentar os principais campos consumidos pelo Power BI, com foco em interpretacao analitica, uso visual e cuidados de leitura.

| Campo | Uso no BI | Observacao |
| --- | --- | --- |
| `IdResultado` | Identificacao tecnica | Nao deve ser usado como indicador de negocio. |
| `CodigoAmostra` | Rastreabilidade da amostra | Util para tabela detalhada e drill-through futuro. |
| `DataColeta` | Eixo temporal | Base para evolucao, filtros e ultima data de coleta. |
| `NomeTipoAmostra` | Segmentacao ambiental | Exemplo: agua tratada, esgoto bruto, corpo hidrico. |
| `NomePonto` | Ponto de monitoramento | Usado para ranking, filtros e mapas futuros. |
| `Municipio` | Contexto geografico | Pode apoiar filtros e leitura regional. |
| `Estado` | Contexto geografico | Mantido para expansao futura. |
| `NomeParametro` | Parametro ambiental | Base para ranking de criticidade. |
| `Categoria` | Agrupamento tecnico | Pode apoiar visoes por familia de parametros. |
| `ValorResultado` | Valor medido | Deve ser interpretado junto de unidade e limites. |
| `UnidadeMedida` | Unidade do resultado | Essencial para tabelas e tooltips. |
| `DataAnalise` | Rastreabilidade laboratorial | Diferente da data de coleta. |
| `ValorMinimo` | Limite inferior didatico | Nao representa limite legal real. |
| `ValorMaximo` | Limite superior didatico | Nao representa limite legal real. |
| `ClassificacaoResultado` | Status analitico | Fonte principal para conformidade no BI. |
| `PossuiLimiteReferencia` | Qualidade interpretativa | Diferencia resultado avaliavel de resultado sem limite. |
| `IndicadorNaoConforme` | Indicador binario | Base para contagem de nao conformidades. |

## Cuidados de Interpretacao

- Resultados sem limite de referencia nao devem ser ocultados.
- Limites sao didaticos e devem ser apresentados como tal.
- Taxas percentuais devem usar como denominador preferencial os resultados com limite.
- Analises por parametro precisam respeitar unidades de medida diferentes.
