# CHANGELOG - QualidadeAmbiental Power BI

Todas as mudancas relevantes deste projeto devem ser registradas neste arquivo.

## [v1.0.0] - 2026-05-20 - Versao portfolio preparada

### Atualizado

- `README.md` reestruturado como case principal de portfolio.
- Incluidas secoes de objetivo, visao geral, screenshots, arquitetura analitica, indicadores, medidas DAX, decisoes tecnicas, validacao tecnica, limitacoes, estrutura do repositorio e instrucoes de abertura.

### Validado

- Prints finais das 8 paginas referenciados no README.
- Repositorio limpo para publicacao, mantendo fora do GitHub arquivos locais de diagnostico, backups, caches e exportacoes CSV.

## [v0.1.3] - 2026-05-19 - Estetica avancada concluida

### Atualizado

- Arquivo `QualidadeAmbiental_Dashboard.pbix` atualizado apos finalizacao da estetica avancada.
- Estrutura de 8 paginas preservada no PBIX final.
- Tamanho do PBIX principal atualizado de `136300` bytes para `149770` bytes apos ajustes visuais.

### Validado

- Backup estrutural `QualidadeAmbiental_Dashboard_backup_estrutura.pbix` preservado com `136300` bytes.
- Paginas atuais do relatorio:
  - `Visao Executiva`
  - `Conformidade Ambiental`
  - `Parametros Criticos`
  - `Evolucao Temporal`
  - `Analise por Parametro`
  - `Analise por Ponto`
  - `Analise por Responsavel`
  - `Validacao Tecnica`

### Proxima etapa

- Preparar evidencias finais para portfolio: prints das paginas, PDF exportado, README final do case e resumo executivo do projeto.

## [v0.1.2] - 2026-05-19 - Governanca final e liberacao para estetica avancada

### Atualizado

- `README.md` atualizado para refletir a estrutura atual de 8 paginas.
- `docs/blueprint_relatorio.md` reescrito com a arquitetura final do relatorio, decisoes de governanca e criterios de liberacao.
- `docs/plano_paginas.md` atualizado com objetivo, publico, elementos e cuidados de cada uma das 8 paginas.
- `powerbi/dax/medidas_base.dax` complementado com medidas de `Parametros Criticos`, `Pontos Afetados` e medidas gerais de apoio.

### Adicionado

- Backup de seguranca `QualidadeAmbiental_Dashboard_backup_estrutura.pbix` criado a partir do arquivo principal `QualidadeAmbiental_Dashboard.pbix`.

### Decisoes

- Mantidos os termos `Parametros Criticos` e `Pontos Afetados` por decisao de governanca do projeto.
- Dashboard tratado como ferramenta exploratoria, com indicadores refletindo filtros e selecoes aplicadas na pagina.

## [v0.1.1] - 2026-05-16 - Retomada do PBIX e status do relatorio

### Validado

- Arquivo `QualidadeAmbiental_Dashboard.pbix` identificado no projeto.
- Pacote `.pbix` inspecionado como arquivo Power BI valido.
- Layout do relatorio contem 1 pagina criada: `Visao Executiva`.
- Pagina `Visao Executiva` contem 8 cards ligados a medidas da tabela `FatoResultadosConformidade`.

### Corrigido

- Registro anterior que indicava ausencia de `.pbix` consolidado foi marcado como desatualizado.

## [v0.1.0] - 2026-05-15 - Estrutura inicial e automacao de dados

### Adicionado

- Estrutura inicial do projeto `QualidadeAmbiental_PowerBI`.
- Documentacao base em `docs/` para escopo analitico, modelo semantico, medidas DAX, dicionario BI, storytelling, plano de paginas e decisoes tecnicas.
- Pasta `powerbi/` para armazenar orientacoes e artefatos do Power BI.
- Pasta `powerbi/dax/` para versionamento auxiliar de medidas DAX.
- Pasta `assets/` para recursos visuais, imagens e evidencias.
- Pasta `data/exports/` para arquivos CSV gerados a partir do SQL Server.
- Automacao Python `scripts/exportar_views_powerbi.py` para exportar views oficiais.
- Automacao Python de apoio para extracao das views oficiais.
- Recomendacao de `DimData` para o primeiro ciclo do modelo Power BI.
- Medidas DAX previstas para `Parametro Mais Critico` e `Ponto Mais Critico`.
- Tipos esperados no Power BI documentados em `docs/modelo_semantico.md`.
- Blueprint tecnico do relatorio em `docs/blueprint_relatorio.md`.
- Arquivo operacional de medidas em `powerbi/dax/medidas_base.dax`.
- Documentacao de Power Query em `powerbi/powerquery/`.
- Decisao tecnica para renomear a tabela fato para `FatoResultadosConformidade`.

### Validado

- Exportacao das views oficiais executada com sucesso via PowerShell fora do sandbox.
- `dbo.VW_ConformidadeResultados`: 72 linhas exportadas.
- `dbo.VW_ResultadosForaDoPadrao`: 7 linhas exportadas.
- `dbo.VW_RankingParametrosCriticos`: 12 linhas exportadas.
- `dbo.VW_EficienciaRemocaoETE`: 5 linhas exportadas.

### Observacoes

- Observacao historica: naquele momento, o projeto Power BI ainda nao possuia arquivo `.pbix` consolidado. O arquivo `QualidadeAmbiental_Dashboard.pbix` foi identificado posteriormente e registrado na versao `v0.1.1`.
- A camada SQL Server segue sendo a fonte oficial das regras de conformidade.
- A camada BI inicia com consumo de CSVs exportados, mantendo caminho aberto para conexao direta ao SQL Server.
