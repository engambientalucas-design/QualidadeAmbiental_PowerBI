# Pasta Power BI

Esta pasta deve armazenar os artefatos relacionados ao Power BI Desktop.

## Conteudo Previsto

- Arquivo `.pbix` do relatorio: `QualidadeAmbiental_Dashboard.pbix`.
- Exportacoes auxiliares do modelo, quando aplicavel.
- Evidencias visuais do dashboard.
- Documentacao especifica de publicacao ou evolucao.

## Convencoes

- O arquivo principal deve usar nome claro, por exemplo:

```text
QualidadeAmbiental_Dashboard.pbix
```

- Medidas DAX relevantes devem ser copiadas tambem para `powerbi/dax/` ou `docs/medidas_dax.md`.
- Alteracoes estruturais relevantes devem ser registradas no `CHANGELOG.md`.

## Status Atual

O PBIX atual possui a pagina `Visao Executiva` com cards de KPI iniciais. A retomada do trabalho esta documentada em:

```text
docs/status_retomada.md
```

## Fonte de Dados Inicial

Usar os CSVs exportados em:

```text
data/exports/
```

Quando a conexao direta ao SQL Server for usada no Power BI Desktop, a decisao deve ser documentada em `docs/decisoes_tecnicas.md`.
