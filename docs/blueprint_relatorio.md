# Blueprint do Relatorio Power BI

## Objetivo do Relatorio

Construir um dashboard analitico para monitoramento de qualidade ambiental, com foco em resultados laboratoriais, conformidade, nao conformidades, parametros criticos, pontos de monitoramento, responsaveis e validacao tecnica.

O relatorio consome dados derivados do SQL Server, mantendo separacao clara entre:

- SQL Server: fonte oficial das regras, classificacoes e integridade dos dados.
- Power BI: camada de modelagem semantica, medidas, visualizacao, exploracao e storytelling.

## Publico-Alvo

- Recrutadores e avaliadores tecnicos analisando o portfolio.
- Tech leads interessados em arquitetura de dados e BI.
- Analistas de dados/BI avaliando modelagem semantica, DAX e experiencia de usuario.
- Profissionais ambientais interessados em leitura executiva dos indicadores.

## Estrutura Atual

O dashboard atual possui 8 paginas:

1. `Visao Executiva`
2. `Conformidade Ambiental`
3. `Parametros Criticos`
4. `Evolucao Temporal`
5. `Analise por Parametro`
6. `Analise por Ponto`
7. `Analise por Responsavel`
8. `Validacao Tecnica`

Essa estrutura foi validada como adequada para portfolio, pois conduz o usuario de uma leitura executiva para uma investigacao tecnica e finaliza com rastreabilidade dos resultados.

## Fonte e Modelo

Fonte analitica principal:

```text
dbo.VW_ConformidadeResultados
```

Arquivo local consumido:

```text
data/exports/conformidade_resultados.csv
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

Configuracao esperada:

- Cardinalidade: muitos para um.
- Direcao de filtro: unica.
- Relacionamento: ativo.

## Governanca de Indicadores

Indicadores principais:

- `Total de Resultados`
- `Resultados com Limite`
- `Resultados sem Limite`
- `Resultados Conformes`
- `Resultados Nao Conformes`
- `Taxa de Conformidade`
- `Taxa de Nao Conformidade`
- `Parametros Criticos`
- `Pontos Afetados`
- `Ultima Data de Coleta`

Definicoes de governanca:

- `Parametros Criticos`: parametros com ocorrencia de nao conformidade no contexto filtrado do relatorio.
- `Pontos Afetados`: pontos de monitoramento com pelo menos uma nao conformidade no contexto filtrado do relatorio.
- `Resultados com Limite`: resultados que possuem referencia minima ou maxima aplicavel.
- `Resultados sem Limite`: resultados sem limite de referencia cadastrado, tratados como limitacao interpretativa e nao como erro automatico.

## Decisao Sobre Interacoes

O dashboard e tratado como ferramenta exploratoria.

Decisao:

```text
Os indicadores refletem o contexto de filtros e selecoes aplicadas na pagina.
```

Implicacao:

- Segmentadores filtram os visuais da pagina.
- Cliques em graficos podem alterar cards e tabelas.
- A clareza deve ser garantida por nota explicativa no relatorio.

Cuidados:

- Evitar titulos que parecam absolutos quando os valores forem contextuais.
- Revisar comportamentos de interacao em modo de leitura.
- Desativar interacoes apenas pontualmente, caso algum visual gere leitura enganosa.

## Notas Tecnicas Obrigatorias

Nota sobre limites:

```text
Os limites utilizados neste dashboard possuem finalidade didatica no contexto do projeto e nao substituem enquadramento legal ou normativo oficial.
```

Nota sobre responsavel:

```text
A analise por responsavel representa rastreabilidade operacional dos registros e nao atribui causa direta as nao conformidades.
```

Nota sobre interacoes:

```text
Os indicadores refletem o contexto de filtros e selecoes aplicadas na pagina.
```

## Criterios Para Avancar a Estetica Avancada

- Estrutura de 8 paginas validada.
- Relacionamento `DimData` x fato validado.
- Medidas principais organizadas na tabela `_Medidas`.
- Medidas percentuais formatadas como porcentagem.
- Campos laboratoriais configurados como `Nao resumir`.
- Pagina `Validacao Tecnica` reforcada com campos de rastreabilidade.
- Notas tecnicas incluidas nas paginas necessarias.
- Termos `Parametros Criticos` e `Pontos Afetados` documentados por governanca.

## Parecer de Maturidade

O projeto esta pronto para a fase de estetica avancada e preparacao de portfolio, desde que a revisao final de agregacoes em tabelas seja confirmada dentro do Power BI Desktop.
