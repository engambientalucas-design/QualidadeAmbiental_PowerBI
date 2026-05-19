# Automacoes do Projeto Power BI

Este projeto deve usar o SQL Server `QualidadeAmbiental` como fonte oficial dos dados e automatizar tarefas repetitivas sempre que possivel.

## Camadas de automacao

1. Diagnostico de ambiente
   - Verifica Python, `pyodbc`, drivers ODBC, Node/npm e conexao SQL.
   - Arquivos principais:
     - `validar_conexao.py`
     - `diagnosticar_instancias_sql.py`
     - `diagnostico_resultado.md`

2. Acesso somente leitura ao SQL Server
   - Usuario recomendado: `codex_readonly`.
   - Script de apoio:
     - `scripts/setup_codex_readonly.sql`

3. Extracao de dados para Power BI
   - Exporta as views oficiais para CSVs consumiveis pelo Power BI.
   - Script principal:
     - `scripts/exportar_views_powerbi.py`
   - Views iniciais recomendadas:
     - `dbo.VW_ConformidadeResultados`
     - `dbo.VW_ResultadosForaDoPadrao`
     - `dbo.VW_RankingParametrosCriticos`
     - `dbo.VW_EficienciaRemocaoETE`

4. Projeto Power BI
   - Criar uma estrutura documentada para medidas DAX, paginas, fontes e validacoes.
   - O Power BI pode conectar diretamente ao SQL Server ou consumir arquivos exportados automaticamente.

## Resolucao do bloqueio atual

O servico `SQL Server (SQLEXPRESS)` esta em execucao e o SSMS conecta em `.\SQLEXPRESS`, mas a conexao via ODBC/sqlcmd ainda falhou a partir desta sessao com erro de criptografia/credenciais do pacote de seguranca.

Status atual:

- SSMS conectado em `.\SQLEXPRESS`.
- `scripts/setup_codex_readonly.sql` executado com senha real.
- `scripts/validar_codex_readonly_ssms.sql` executado sem erros.

Proximos ajustes recomendados:

1. Definir a senha em variavel de ambiente local antes de executar automacoes:

```powershell
$env:QA_SQL_PASSWORD="SENHA_REAL_DO_CODEX_READONLY"
```

2. Reexecutar o diagnostico Python:

```powershell
C:\Users\lucas\AppData\Local\Python\pythoncore-3.14-64\python.exe validar_conexao.py
```

3. Exportar dados para o Power BI:

```powershell
C:\Users\lucas\AppData\Local\Python\pythoncore-3.14-64\python.exe .\scripts\exportar_views_powerbi.py
```

4. No Power BI Desktop, usar os CSVs de `data/exports/` como fonte inicial ou conectar direto ao SQL Server quando a conexao ODBC estiver validada.

## Observacao sobre MCP

O pacote npm `mcp-sqlserver` foi despublicado do npm. Portanto, o MCP nao deve ser tratado como bloqueador do projeto Power BI neste momento.

O caminho mais estavel para automacoes locais agora e:

- Python + `pyodbc` para extracao/validacao.
- Power BI Desktop para modelagem e visualizacao.
- CSV/Parquet gerado automaticamente como camada intermediaria, se necessario.
