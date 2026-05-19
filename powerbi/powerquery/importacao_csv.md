# Importacao dos CSVs

## Objetivo

Documentar o processo de importacao dos arquivos CSV gerados pela automacao local a partir das views oficiais do SQL Server.

## Origem Esperada

```text
data/exports/
```

Arquivo principal:

```text
data/exports/conformidade_resultados.csv
```

Arquivos auxiliares:

```text
data/exports/resultados_fora_padrao.csv
data/exports/ranking_parametros_criticos.csv
data/exports/eficiencia_remocao_ete.csv
data/exports/manifest.json
```

## Fluxo de Importacao

### 1. Importar Arquivo

No Power BI Desktop:

```text
Obter dados -> Texto/CSV -> data/exports/conformidade_resultados.csv
```

Confirmar separador:

```text
;
```

Codificacao recomendada:

```text
UTF-8
```

### 2. Promover Cabecalhos

Garantir que a primeira linha seja usada como cabecalho da consulta.

### 3. Ajustar Tipos

Aplicar tipos conforme o contrato do modelo:

- Datas: `DataColeta`, `DataAnalise`.
- Hora: `HoraColeta`.
- Decimais: `ValorResultado`, `ValorMinimo`, `ValorMaximo`.
- Inteiros: IDs, `PossuiLimiteReferencia`, `IndicadorNaoConforme`.
- Texto: campos descritivos.

### 4. Validar Colunas

Confirmar a presenca das colunas obrigatorias:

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

### 5. Renomear Consulta

Renomear a consulta principal para:

```text
FatoResultadosConformidade
```

Justificativa: o nome explicita que a tabela tem papel de fato analitico no modelo Power BI.

### 6. Carregar no Modelo

Carregar a consulta no modelo semantico.

Nao carregar tabelas auxiliares sem necessidade visual clara. Elas podem ser importadas posteriormente como apoio para validacao ou paginas especificas.

### 7. Criar DimData

Criar `DimData` quando iniciar a pagina de evolucao temporal.

Relacionamento recomendado:

```text
DimData[Date] -> FatoResultadosConformidade[DataColeta]
```

## Checklist Antes dos Visuais

- [ ] CSV principal atualizado pela automacao.
- [ ] Separador `;` reconhecido corretamente.
- [ ] Consulta renomeada para `FatoResultadosConformidade`.
- [ ] Tipos de dados revisados.
- [ ] Datas reconhecidas como data, nao texto.
- [ ] Valores numericos reconhecidos como decimal.
- [ ] Indicadores binarios reconhecidos como inteiro ou booleano.
- [ ] Colunas obrigatorias presentes.
- [ ] `DimData` criada ou decisao de adiamento documentada.
- [ ] Medidas base criadas.
- [ ] Medidas percentuais formatadas como percentual.
- [ ] Resultados sem limite permanecem visiveis.

## Observacoes Tecnicas

- A importacao via CSV e a camada operacional local do projeto, nao substitui o SQL Server como fonte oficial.
- A view `dbo.VW_ConformidadeResultados` permanece como contrato analitico principal.
- Caso a fonte mude para conexao direta SQL Server no futuro, o modelo semantico deve preservar nomes, tipos e medidas sempre que possivel.
