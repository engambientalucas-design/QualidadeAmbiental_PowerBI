# Refinamentos Senior - Dashboard Qualidade Ambiental

Data: 2026-05-18

## Diagnostico Executivo

O dashboard esta em estagio avancado e possui boa maturidade analitica. A estrutura de 8 paginas esta coerente com uma entrega corporativa: inicia pela visao executiva, aprofunda conformidade, explora criticidade por parametro, ponto e responsavel, e fecha com validacao tecnica.

Classificacao atual:

```text
Pronto com ajustes menores
```

O projeto nao exige reestruturacao. Os refinamentos necessarios estao concentrados em governanca de indicadores, nomenclatura, configuracao de agregacoes, interacoes entre visuais e fortalecimento da pagina de validacao tecnica.

## 1. Ajustes Criticos

### 1.1 Corrigir agregacao de valores laboratoriais

Problema identificado:

Algumas tabelas exibem campos como:

- `Sum(ValorResultado)`
- `Sum(ValorMinimo)`
- `Sum(ValorMaximo)`
- `Sum(IndicadorNaoConforme)`
- `Sum(PossuiLimiteReferencia)`

Risco:

Valores laboratoriais nao devem ser somados. Somar pH, turbidez, DBO, cloro, limites minimos ou limites maximos pode gerar interpretacao tecnicamente incorreta.

Acao recomendada:

Configurar esses campos como:

```text
Nao resumir
```

Aplicar principalmente nas paginas:

- `Conformidade Ambiental`
- `Parametros Criticos`
- `Analise por Parametro`
- `Analise por Ponto`
- `Analise por Responsavel`
- `Validacao Tecnica`

Prioridade:

```text
Critica
```

### 1.2 Revisar medidas com o termo Geral

Problema identificado:

Existem medidas/cards com nomes como:

- `Total Resultados Geral`
- `Resultados Nao Conformes Geral`
- `Taxa Nao Conformidade Geral %`
- `Parametros Criticos Geral`

Risco:

O termo `Geral` pode significar coisas diferentes:

- Total da base inteira.
- Total apos filtros da pagina.
- Total ignorando apenas a selecao de um grafico.
- Total ignorando segmentadores.

Acao recomendada:

Decidir conceitualmente o comportamento de cada medida.

Se a medida deve respeitar filtros da pagina, renomear para:

- `Total de Resultados no Contexto`
- `Nao Conformes no Contexto`
- `Taxa de Nao Conformidade no Contexto`

Se a medida deve ignorar filtros especificos, explicitar no DAX com `REMOVEFILTERS`.

Exemplo:

```DAX
Resultados Nao Conformes Geral Parametro =
CALCULATE (
    [Resultados Nao Conformes],
    REMOVEFILTERS ( FatoResultadosConformidade[NomeParametro] )
)
```

Prioridade:

```text
Critica
```

### 1.3 Garantir conceito correto de Pontos Afetados

Problema identificado:

O nome `Pontos Afetados` so e correto se contar pontos com pelo menos uma nao conformidade.

Acao recomendada:

Validar ou criar a medida:

```DAX
Pontos com Nao Conformidade =
CALCULATE (
    DISTINCTCOUNT ( FatoResultadosConformidade[NomePonto] ),
    FatoResultadosConformidade[IndicadorNaoConforme] = 1
)
```

Nome recomendado para o card:

```text
Pontos com Nao Conformidade
```

Evitar o termo `Pontos Afetados` se nao houver definicao ambiental formal para "afetado".

Prioridade:

```text
Critica
```

### 1.4 Garantir conceito correto de Parametros Criticos

Problema identificado:

O nome `Parametros Criticos` pode ser ambiguo. Ele pode indicar:

- Quantidade de parametros com nao conformidade.
- Parametro mais critico.
- Total de parametros avaliados.
- Ranking de parametros.

Acao recomendada:

Usar nomes mais precisos:

- `Parametros com Nao Conformidade`
- `Parametro Mais Critico`
- `Parametros Avaliados`

Medida recomendada:

```DAX
Parametros com Nao Conformidade =
CALCULATE (
    DISTINCTCOUNT ( FatoResultadosConformidade[NomeParametro] ),
    FatoResultadosConformidade[IndicadorNaoConforme] = 1
)
```

Prioridade:

```text
Critica
```

## 2. Ajustes Importantes

### 2.1 Criar uma tabela exclusiva para medidas

Problema identificado:

Algumas medidas aparecem associadas semanticamente a `DimData`.

Risco:

Embora funcione no Power BI, isso enfraquece a governanca do modelo. Um avaliador tecnico pode interpretar como falta de organizacao semantica.

Acao recomendada:

Criar uma tabela chamada:

```text
_Medidas
```

Mover ou organizar visualmente as medidas nela:

- Medidas de volume.
- Medidas de conformidade.
- Medidas percentuais.
- Medidas de ranking.
- Medidas temporais.
- Medidas de apoio visual.

Prioridade:

```text
Importante
```

### 2.2 Padronizar nomenclatura dos indicadores

Problema identificado:

Alguns nomes estao corretos, mas podem ficar mais claros e mais executivos.

Padrao recomendado:

| Nome atual | Nome recomendado |
| --- | --- |
| `Total Resultados` | `Total de Resultados` |
| `Resultados Com Limite` | `Resultados com Limite` ou `Resultados Avaliaveis` |
| `Resultados Sem Limite` | `Resultados sem Limite de Referencia` |
| `Taxa Conformidade %` | `Taxa de Conformidade` |
| `Taxa Nao Conformidade %` | `Taxa de Nao Conformidade` |
| `Ultima Data Coleta` | `Ultima Data de Coleta` |
| `Pontos Afetados` | `Pontos com Nao Conformidade` |
| `Parametros Criticos` | `Parametros com Nao Conformidade` |

Prioridade:

```text
Importante
```

### 2.3 Revisar interacoes dos cards com graficos

Problema identificado:

Cards executivos podem mudar quando o usuario clica em barras ou categorias de graficos.

Risco:

O usuario pode interpretar um card filtrado como se fosse um total geral.

Acao recomendada:

Na pagina `Visao Executiva`:

- Segmentadores devem filtrar todos os visuais.
- Graficos podem filtrar outros graficos e tabelas.
- Graficos nao devem filtrar cards principais, salvo quando o titulo deixar claro que o valor esta filtrado.

Configuracao recomendada:

```text
Formatar > Editar interacoes > Nenhum para cards principais
```

Aplicar especialmente aos cards:

- `Total de Resultados`
- `Resultados com Limite`
- `Resultados Conformes`
- `Resultados Nao Conformes`
- `Taxa de Conformidade`
- `Taxa de Nao Conformidade`

Prioridade:

```text
Importante
```

### 2.4 Usar DimData de forma consistente

Problema identificado:

Algumas paginas usam `DimData[Date]`, enquanto outras podem usar diretamente `FatoResultadosConformidade[DataColeta]`.

Risco:

Inconsistencia temporal, filtros duplicados e comportamento diferente entre paginas.

Acao recomendada:

Padronizar:

```text
Segmentadores e eixos temporais devem usar DimData[Date]
```

Manter `DataColeta` na fato apenas para tabelas de detalhe e validacao.

Prioridade:

```text
Importante
```

### 2.5 Atualizar a documentacao para refletir as 8 paginas

Problema identificado:

A documentacao inicial ainda descreve parcialmente um escopo de 6 paginas.

Acao recomendada:

Atualizar:

- `docs/blueprint_relatorio.md`
- `docs/plano_paginas.md`
- `README.md`
- `CHANGELOG.md`

Nova estrutura oficial:

1. `Visao Executiva`
2. `Conformidade Ambiental`
3. `Parametros Criticos`
4. `Evolucao Temporal`
5. `Analise por Parametro`
6. `Analise por Ponto`
7. `Analise por Responsavel`
8. `Validacao Tecnica`

Prioridade:

```text
Importante
```

## 3. Reforcos na Validacao Tecnica

### 3.1 Incluir campos de rastreabilidade

Problema identificado:

A pagina de validacao tecnica ja esta bem direcionada, mas pode ficar mais forte para auditoria.

Campos recomendados:

- `IdResultado`
- `CodigoAmostra`
- `DataColeta`
- `DataAnalise`
- `NomeTipoAmostra`
- `NomePonto`
- `NomeParametro`
- `ValorResultado`
- `UnidadeMedida`
- `ValorMinimo`
- `ValorMaximo`
- `ReferenciaNormativa`
- `MetodoAnalise`
- `ClassificacaoResultado`
- `PossuiLimiteReferencia`
- `IndicadorNaoConforme`
- `NomeResponsavel`

Objetivo:

Permitir explicar por que cada resultado foi classificado como:

- Conforme.
- Acima do limite maximo.
- Abaixo do limite minimo.
- Sem limite de referencia.

Prioridade:

```text
Importante
```

### 3.2 Adicionar observacao tecnica sobre limites

Problema identificado:

O projeto utiliza limites didaticos.

Risco:

Um usuario pode interpretar os limites como referencia legal oficial.

Texto recomendado para rodape:

```text
Os limites utilizados neste dashboard possuem finalidade didatica no contexto do projeto e nao substituem enquadramento legal ou normativo oficial.
```

Prioridade:

```text
Importante
```

## 4. Refinamentos de Experiencia do Usuario

### 4.1 Fortalecer subtitulos por pagina

Acao recomendada:

Adicionar subtitulo curto que explique a pergunta analitica da pagina.

Exemplos:

| Pagina | Subtitulo recomendado |
| --- | --- |
| `Visao Executiva` | `Panorama geral da conformidade dos resultados ambientais` |
| `Conformidade Ambiental` | `Distribuicao dos resultados por classificacao, tipo de amostra e ponto` |
| `Parametros Criticos` | `Parametros com maior incidencia de nao conformidade` |
| `Evolucao Temporal` | `Comportamento dos resultados e desvios ao longo das coletas` |
| `Analise por Parametro` | `Investigacao detalhada por parametro monitorado` |
| `Analise por Ponto` | `Comparacao dos pontos de monitoramento e concentracao de desvios` |
| `Analise por Responsavel` | `Rastreabilidade operacional dos resultados por responsavel` |
| `Validacao Tecnica` | `Base detalhada para conferencia da classificacao dos resultados` |

Prioridade:

```text
Melhoria opcional
```

### 4.2 Cuidado especial na pagina Analise por Responsavel

Problema identificado:

Nao conformidade por responsavel pode ser interpretada como falha individual.

Acao recomendada:

Usar linguagem de rastreabilidade, nao responsabilizacao.

Texto recomendado:

```text
A analise por responsavel representa rastreabilidade operacional dos registros e nao atribui causa direta as nao conformidades.
```

Prioridade:

```text
Importante
```

### 4.3 Evitar excesso de filtros redundantes

Acao recomendada:

Manter filtros que realmente alteram a leitura da pagina.

Padrao sugerido:

- Paginas executivas: data, tipo de amostra, parametro, ponto.
- Paginas tecnicas: data, parametro, ponto, classificacao.
- Responsavel: responsavel, ponto, parametro, classificacao.
- Validacao tecnica: data, parametro, ponto, tipo de amostra, classificacao.

Prioridade:

```text
Melhoria opcional
```

## 5. Medidas DAX Recomendadas

### 5.1 Medidas base

```DAX
Total de Resultados =
COUNTROWS ( FatoResultadosConformidade )
```

```DAX
Resultados com Limite =
CALCULATE (
    [Total de Resultados],
    FatoResultadosConformidade[PossuiLimiteReferencia] = 1
)
```

```DAX
Resultados sem Limite =
CALCULATE (
    [Total de Resultados],
    FatoResultadosConformidade[PossuiLimiteReferencia] = 0
)
```

```DAX
Resultados Conformes =
CALCULATE (
    [Total de Resultados],
    FatoResultadosConformidade[ClassificacaoResultado] = "Conforme"
)
```

```DAX
Resultados Nao Conformes =
CALCULATE (
    [Total de Resultados],
    FatoResultadosConformidade[IndicadorNaoConforme] = 1
)
```

### 5.2 Medidas percentuais

```DAX
Taxa de Conformidade =
DIVIDE ( [Resultados Conformes], [Resultados com Limite] )
```

```DAX
Taxa de Nao Conformidade =
DIVIDE ( [Resultados Nao Conformes], [Resultados com Limite] )
```

```DAX
Taxa sem Limite =
DIVIDE ( [Resultados sem Limite], [Total de Resultados] )
```

### 5.3 Medidas de criticidade

```DAX
Parametros com Nao Conformidade =
CALCULATE (
    DISTINCTCOUNT ( FatoResultadosConformidade[NomeParametro] ),
    FatoResultadosConformidade[IndicadorNaoConforme] = 1
)
```

```DAX
Pontos com Nao Conformidade =
CALCULATE (
    DISTINCTCOUNT ( FatoResultadosConformidade[NomePonto] ),
    FatoResultadosConformidade[IndicadorNaoConforme] = 1
)
```

### 5.4 Medida temporal

```DAX
Ultima Data de Coleta =
MAX ( FatoResultadosConformidade[DataColeta] )
```

## 6. Ordem Recomendada de Execucao

### Fase 1 - Correcoes tecnicas obrigatorias

1. Corrigir agregacoes indevidas nas tabelas.
2. Revisar medidas com o termo `Geral`.
3. Validar conceito de `Pontos Afetados`.
4. Validar conceito de `Parametros Criticos`.
5. Garantir que a pagina de validacao tecnica tenha campos de rastreabilidade suficientes.

### Fase 2 - Governanca e clareza

1. Criar tabela `_Medidas`.
2. Padronizar nomes dos indicadores.
3. Atualizar documentacao para as 8 paginas.
4. Revisar interacoes entre graficos e cards.
5. Padronizar uso de `DimData[Date]`.

### Fase 3 - Polimento final

1. Ajustar subtitulos por pagina.
2. Revisar rodapes explicativos.
3. Ajustar alinhamentos, espacamentos e consistencia visual.
4. Testar filtros cruzados em todas as paginas.
5. Fazer revisao final com o dashboard em modo de leitura.

## 7. Checklist Final

- [ ] Valores laboratoriais configurados como `Nao resumir`.
- [ ] Medidas com `Geral` revisadas conceitualmente.
- [ ] `Pontos Afetados` renomeado ou validado.
- [ ] `Parametros Criticos` renomeado ou validado.
- [ ] Tabela `_Medidas` criada.
- [ ] Medidas percentuais formatadas como percentual.
- [ ] `DimData[Date]` usada em segmentadores e eixos temporais.
- [ ] Interacoes dos cards executivos revisadas.
- [ ] Pagina de validacao tecnica com campos de rastreabilidade completos.
- [ ] Rodape sobre limites didaticos incluido onde necessario.
- [ ] Pagina de responsavel com texto de rastreabilidade, nao responsabilizacao.
- [ ] Documentacao atualizada para 8 paginas.
- [ ] Dashboard testado com filtros de data, ponto, parametro, classificacao e responsavel.

## Parecer Final

O dashboard ja possui arquitetura analitica consistente e narrativa adequada para apresentacao profissional. O foco agora deve ser elevar a confiabilidade tecnica da entrega: corrigir agregacoes, eliminar ambiguidades de nomenclatura, organizar medidas e reforcar a validacao dos dados.

Depois desses refinamentos, o projeto ficara alinhado a um padrao corporativo de entrega em Power BI, com boa leitura executiva, capacidade de investigacao tecnica e governanca minima dos indicadores.
