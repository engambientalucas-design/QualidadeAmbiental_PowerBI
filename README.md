# QualidadeAmbiental Power BI

Projeto de Business Intelligence derivado do repositório `QualidadeAmbiental_SQLServer`, com foco em modelagem semantica, indicadores ambientais, medidas DAX, storytelling analitico e documentacao tecnica para portfolio profissional.

## Visao Geral

O projeto `QualidadeAmbiental_PowerBI` representa a camada de BI/Analytics da solucao de monitoramento ambiental. A fonte confiavel dos dados permanece no SQL Server, onde estao centralizadas a modelagem relacional, regras de conformidade, staging, validacoes, procedures, views e auditoria.

Esta camada Power BI nao deve duplicar regras complexas ja tratadas no banco. Seu papel e transformar dados confiaveis em leitura executiva, indicadores de desempenho, analise temporal, recortes por ponto de monitoramento e comunicacao visual clara.

## Fonte Inicial

Fonte principal inicial:

```text
dbo.VW_ConformidadeResultados
```

Views auxiliares exportadas para analise:

```text
dbo.VW_ResultadosForaDoPadrao
dbo.VW_RankingParametrosCriticos
dbo.VW_EficienciaRemocaoETE
```

O projeto ja possui automacao local para exportar essas views para CSVs em `data/exports/`.

## Estrutura

```text
QualidadeAmbiental_PowerBI/
|-- assets/
|   `-- README.md
|-- data/
|   `-- exports/
|       |-- README.md
|       `-- *.csv
|-- docs/
|   |-- decisoes_tecnicas.md
|   |-- dicionario_bi.md
|   |-- escopo_analitico.md
|   |-- medidas_dax.md
|   |-- modelo_semantico.md
|   |-- plano_paginas.md
|   `-- storytelling.md
|-- powerbi/
|   |-- README.md
|   `-- dax/
|       `-- README.md
|-- scripts/
|   |-- exportar_views_powerbi.py
|   |-- setup_codex_readonly.sql
|   `-- validar_codex_readonly_ssms.sql
|-- .env.example
|-- .gitignore
|-- CHANGELOG.md
|-- README.md
|-- README_AUTOMACOES.md
`-- requirements.txt
```

## Estrutura Atual do Dashboard

O dashboard atual possui 8 paginas:

1. Visao Executiva
2. Conformidade Ambiental
3. Parametros Criticos
4. Evolucao Temporal
5. Analise por Parametro
6. Analise por Ponto
7. Analise por Responsavel
8. Validacao Tecnica

## Estado Atual do PBIX

Arquivo principal identificado:

```text
QualidadeAmbiental_Dashboard.pbix
```

Status atual:

- Estrutura analitica de 8 paginas concluida.
- Relacionamento `DimData` x `FatoResultadosConformidade` validado.
- Medidas principais organizadas no modelo.
- Pagina `Validacao Tecnica` reforcada para rastreabilidade.
- Projeto liberado para estetica avancada e preparacao de portfolio, com revisao final de agregacoes em tabelas.

Detalhes registrados em:

```text
docs/status_retomada.md
```

## KPIs Iniciais

- Total de resultados
- Resultados com limite
- Resultados sem limite
- Resultados conformes
- Resultados nao conformes
- Taxa de conformidade
- Taxa de nao conformidade
- Parametro mais critico
- Ponto com maior incidencia de nao conformidades
- Ultima data de coleta

## Automacao de Dados

Para atualizar os arquivos consumidos pelo Power BI:

```powershell
C:\Users\lucas\AppData\Local\Python\pythoncore-3.14-64\python.exe .\scripts\exportar_views_powerbi.py --auth windows
```

Os arquivos gerados ficam em:

```text
data/exports/
```

## Principios Tecnicos

- SQL Server e a fonte oficial das regras e classificacoes ambientais.
- Power BI e responsavel por modelagem semantica, medidas, visualizacao e storytelling.
- CSVs exportados sao camada operacional local para desenvolvimento e demonstracao.
- Regras de conformidade nao devem ser reimplementadas em DAX sem justificativa.
- A documentacao deve explicar decisoes tecnicas como um projeto avaliado em contexto profissional.
- Os indicadores refletem o contexto de filtros e selecoes aplicadas na pagina.
- Limites de referencia usados no projeto possuem finalidade didatica e nao substituem enquadramento legal ou normativo oficial.
