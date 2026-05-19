# Decisoes Tecnicas

## DT-001 - SQL Server como fonte oficial

Decisao: manter o SQL Server como fonte oficial das regras ambientais, classificacoes de conformidade e integridade dos dados.

Justificativa: o projeto `QualidadeAmbiental_SQLServer` ja consolida modelagem, views, procedures, staging, validacoes e auditoria. Recriar essas regras no Power BI aumentaria duplicidade e risco de divergencia.

## DT-002 - View principal para o primeiro ciclo

Decisao: usar `dbo.VW_ConformidadeResultados` como fonte principal inicial do dashboard.

Justificativa: a view ja entrega a granularidade necessaria para os KPIs iniciais, preservando rastreabilidade por amostra, parametro, ponto, data e classificacao.

## DT-003 - CSV exportado como camada local de desenvolvimento

Decisao: usar CSVs exportados em `data/exports/` como camada local de desenvolvimento e demonstracao.

Justificativa: essa abordagem permite versionar a estrutura de consumo, testar o Power BI sem depender de conexao ativa em todos os momentos e manter uma trilha clara entre SQL Server e BI.

## DT-004 - MCP nao bloqueia o projeto

Decisao: tratar MCP SQL Server como opcional no momento.

Justificativa: o pacote npm `mcp-sqlserver` foi despublicado. A automacao Python + ODBC ja atende ao fluxo essencial de extracao e validacao local.

## DT-005 - DAX focado em agregacao e semantica

Decisao: usar DAX para medidas, taxas, rankings visuais e apoio a storytelling, sem duplicar regra de conformidade.

Justificativa: esse desenho reforca separacao de responsabilidades e torna o modelo mais manutenivel.

## DT-006 - Criacao de DimData no primeiro ciclo

Decisao: criar `DimData` no Power BI ja no primeiro ciclo do relatorio.

Justificativa: a evolucao temporal e uma pagina prevista no escopo inicial. Uma dimensao de datas melhora filtros, ordenacao, hierarquia temporal e clareza do modelo semantico, sem deslocar regras ambientais do SQL Server para o BI.

## DT-007 - Nome da tabela fato no Power BI

Decisao: renomear a consulta principal de `ConformidadeResultados` para `FatoResultadosConformidade` no Power BI.

Justificativa: o nome `FatoResultadosConformidade` comunica melhor a funcao da tabela no modelo semantico, deixando claro que ela representa o fato analitico central do relatorio. O nome anterior permanece como referencia historica da view/arquivo exportado.
