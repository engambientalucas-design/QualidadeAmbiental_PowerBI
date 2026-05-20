# CHANGELOG - QualidadeAmbiental Power BI

Todas as mudanças relevantes deste projeto devem ser registradas neste arquivo.

## [v1.0.1] - 2026-05-20 - Correção de conversão decimal e revisão final

### Corrigido

- Corrigida a conversão dos campos laboratoriais `ValorResultado`, `ValorMinimo` e `ValorMaximo` no Power Query.
- Preservada a estabilidade dos tipos de datas, identificadores e textos após a correção dos campos numéricos.
- Registrado tratamento específico para os campos numéricos laboratoriais com localidade adequada para valores decimais.
- Corrigida a escala de exibição dos valores laboratoriais no relatório.

### Validado

- Valores laboratoriais exibidos em escala correta no Power BI.
- Estrutura analítica do modelo preservada após a correção.
- Relacionamento entre `DimData` e `FatoResultadosConformidade` mantido ativo.
- Páginas do dashboard carregando corretamente após a atualização.
- Arquivo `QualidadeAmbiental_Dashboard.pbix` confirmado na raiz do repositório.
- Oito screenshots finais confirmados em `assets/screenshots/`.

## [v1.0.0] - 2026-05-20 - Versão de portfólio preparada

### Atualizado

- `README.md` reestruturado como case principal de portfólio.
- Incluídas seções de objetivo, visão geral, screenshots, arquitetura analítica, indicadores, medidas DAX, decisões técnicas, validação técnica, limitações, estrutura do repositório e instruções de abertura.
- Documentada a relação entre este projeto Power BI e o projeto `QualidadeAmbiental_SQLServer`.
- Reforçado o posicionamento do dashboard como camada analítica de um ecossistema de dados ambientais.

### Validado

- Prints finais das 8 páginas referenciados no README.
- Repositório limpo para publicação, mantendo fora do GitHub arquivos locais de diagnóstico, backups, caches e exportações CSV.

## [v0.1.3] - 2026-05-19 - Estética avançada concluída

### Atualizado

- Arquivo `QualidadeAmbiental_Dashboard.pbix` atualizado após a finalização da estética avançada.
- Estrutura de 8 páginas preservada no PBIX final.
- Layout visual ajustado para melhorar leitura, contraste e apresentação executiva.

### Validado

- Backup estrutural mantido localmente antes da etapa de estética avançada.
- Páginas atuais do relatório:
  - `Visão Executiva`
  - `Conformidade Ambiental`
  - `Parâmetros Críticos`
  - `Evolução Temporal`
  - `Análise por Parâmetro`
  - `Análise por Ponto`
  - `Análise por Responsável`
  - `Validação Técnica`

### Encaminhamento

- Projeto liberado para preparação da versão final de portfólio.

## [v0.1.2] - 2026-05-19 - Governança final e liberação para estética avançada

### Atualizado

- `README.md` atualizado para refletir a estrutura atual de 8 páginas.
- `docs/blueprint_relatorio.md` reescrito com a arquitetura final do relatório, decisões de governança e critérios de liberação.
- `docs/plano_paginas.md` atualizado com objetivo, público, elementos e cuidados de cada uma das 8 páginas.
- `powerbi/dax/medidas_base.dax` complementado com medidas de `Parâmetros Críticos`, `Pontos Afetados` e medidas gerais de apoio.

### Adicionado

- Backup de segurança criado localmente a partir do arquivo principal `QualidadeAmbiental_Dashboard.pbix`.

### Decisões

- Mantidos os termos `Parâmetros Críticos` e `Pontos Afetados` por decisão de governança do projeto.
- Dashboard tratado como ferramenta exploratória, com indicadores refletindo filtros e seleções aplicadas na página.

## [v0.1.1] - 2026-05-16 - Retomada do PBIX e status do relatório

### Validado

- Arquivo `QualidadeAmbiental_Dashboard.pbix` identificado no projeto.
- Pacote `.pbix` inspecionado como arquivo Power BI válido.
- Layout do relatório continha 1 página criada: `Visão Executiva`.
- Página `Visão Executiva` continha 8 cards ligados a medidas da tabela `FatoResultadosConformidade`.

### Corrigido

- Registro anterior que indicava ausência de `.pbix` consolidado foi marcado como desatualizado.

## [v0.1.0] - 2026-05-15 - Estrutura inicial e automação de dados

### Adicionado

- Estrutura inicial do projeto `QualidadeAmbiental_PowerBI`.
- Documentação base em `docs/` para escopo analítico, modelo semântico, medidas DAX, dicionário BI, storytelling, plano de páginas e decisões técnicas.
- Pasta `powerbi/` para armazenar orientações e artefatos do Power BI.
- Pasta `powerbi/dax/` para versionamento auxiliar de medidas DAX.
- Pasta `assets/` para recursos visuais, imagens e evidências.
- Pasta `data/exports/` para arquivos CSV gerados a partir do SQL Server.
- Automação Python `scripts/exportar_views_powerbi.py` para exportar views oficiais.
- Recomendação de `DimData` para o primeiro ciclo do modelo Power BI.
- Medidas DAX previstas para `Parâmetro Mais Crítico` e `Ponto Mais Crítico`.
- Tipos esperados no Power BI documentados em `docs/modelo_semantico.md`.
- Blueprint técnico do relatório em `docs/blueprint_relatorio.md`.
- Arquivo operacional de medidas em `powerbi/dax/medidas_base.dax`.
- Documentação de Power Query em `powerbi/powerquery/`.
- Decisão técnica para renomear a tabela fato para `FatoResultadosConformidade`.

### Validado

- Exportação das views oficiais executada com sucesso via PowerShell fora do sandbox.
- `dbo.VW_ConformidadeResultados`: 72 linhas exportadas.
- `dbo.VW_ResultadosForaDoPadrao`: 7 linhas exportadas.
- `dbo.VW_RankingParametrosCriticos`: 12 linhas exportadas.
- `dbo.VW_EficienciaRemocaoETE`: 5 linhas exportadas.

### Observações

- Observação histórica: naquele momento, o projeto Power BI ainda não possuía arquivo `.pbix` consolidado. O arquivo `QualidadeAmbiental_Dashboard.pbix` foi identificado posteriormente e registrado na versão `v0.1.1`.
- A camada SQL Server segue sendo a fonte oficial das regras de conformidade.
- A camada BI inicia com consumo de CSVs exportados, mantendo caminho aberto para conexão direta ao SQL Server.
