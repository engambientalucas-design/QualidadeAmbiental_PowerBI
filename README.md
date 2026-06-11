<div align="center">

<br/>

```
╔═══════════════════════════════════════════════════════════════╗
║          Q U A L I D A D E   A M B I E N T A L               ║
║                    Power BI · Analytics Layer                 ║
╚═══════════════════════════════════════════════════════════════╝
```

**Executive and technical dashboard for environmental quality monitoring.**  
Analytical continuation of `QualidadeAmbiental_SQLServer` — Power Query · DAX · Semantic Model · Storytelling.

<br/>

[![Power BI](https://img.shields.io/badge/Power%20BI-F2C811?style=flat-square&logo=powerbi&logoColor=black)](https://powerbi.microsoft.com)
[![DAX](https://img.shields.io/badge/DAX-0078D4?style=flat-square&logo=microsoft&logoColor=white)](#dax-measures)
[![SQL Server](https://img.shields.io/badge/SQL%20Server-CC2927?style=flat-square&logo=microsoftsqlserver&logoColor=white)](https://github.com/your-user/QualidadeAmbiental_SQLServer)
[![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)](#repository-structure)
[![Status](https://img.shields.io/badge/status-portfolio%20complete-1A8C4E?style=flat-square)](#project-status)

</div>

---

## 📋 Overview

**QualidadeAmbiental\_PowerBI** is the analytical layer of the `QualidadeAmbiental` data ecosystem. It consumes the official views produced by the SQL Server project and delivers an executive and technical dashboard covering conformance indicators, critical parameters, collection points, temporal trends, and full result auditability.

The separation between repositories reflects a deliberate architectural boundary:

| Repository | Responsibility |
|---|---|
| [`QualidadeAmbiental_SQLServer`](https://github.com/your-user/QualidadeAmbiental_SQLServer) | Relational modeling · business rules · conformance views · data contracts |
| `QualidadeAmbiental_PowerBI` | Semantic model · Power Query transformations · DAX measures · reporting · storytelling |

**End-to-end data flow:**

```
SQL Server
    └── dbo.VW_ConformidadeResultados (official view)
            │
            ▼
    exportar_views_powerbi.py  ──►  data/exports/*.csv
            │
            ▼
    Power Query  ──►  FatoResultadosConformidade + DimData
            │
            ▼
    DAX Measures  ──►  Conformance · Criticality · Temporal · Audit
            │
            ▼
    Dashboard  ──►  8 analytical pages
```

> Reference limits are **didactic** and do not constitute regulatory thresholds without specific normative validation.

---

## 🗂 Table of Contents

- [Semantic Model](#semantic-model)
- [Dashboard Pages](#dashboard-pages)
- [DAX Measures](#dax-measures)
- [Indicator Governance](#indicator-governance)
- [Technical Decisions](#technical-decisions)
- [Validation Indicators](#validation-indicators)
- [Repository Structure](#repository-structure)
- [How to Open](#how-to-open)
- [Limitations](#limitations)
- [Technologies](#technologies)

---

## 🧩 Semantic Model

```
  ┌─────────────────────────────────────────────────────────────────┐
  │                     Power BI Semantic Model                     │
  ├─────────────────────────────────────────────────────────────────┤
  │                                                                 │
  │   DimData                      FatoResultadosConformidade       │
  │   ┌──────────────────┐         ┌───────────────────────────┐   │
  │   │ Date  (PK)       │─────────│ DataColeta  (FK)          │   │
  │   │ Year             │ 1  :  * │ NomeParametro             │   │
  │   │ Month            │         │ NomePonto                 │   │
  │   │ MonthName        │         │ NomeResponsavel           │   │
  │   │ Quarter          │         │ TipoAmostra               │   │
  │   │ YearMonth        │         │ ValorResultado            │   │
  │   └──────────────────┘         │ UnidadeMedida             │   │
  │                                │ ValorMinimo               │   │
  │   Relationship config:         │ ValorMaximo               │   │
  │   · Cardinality: many-to-one   │ Classificacao             │   │
  │   · Cross-filter: single       │ IndicadorNaoConforme      │   │
  │   · Status: active             │ IndicadorComLimite        │   │
  │                                └───────────────────────────┘   │
  │                                                                 │
  └─────────────────────────────────────────────────────────────────┘
```

**Source:** `dbo.VW_ConformidadeResultados` — official SQL Server view.  
The semantic model does not re-implement conformance rules. It aggregates and communicates what the database layer has already classified.

---

## 🖥 Dashboard Pages

The report follows a deliberate analytical journey: executive reading → dimensional breakdown → technical audit.

```
  Page 1 · Executive Overview
  ───────────────────────────────────────────────────────────────────
  Global KPIs: total results · conformance rate · non-conformances
  High-level summary for non-technical stakeholders

  Page 2 · Environmental Conformance
  ───────────────────────────────────────────────────────────────────
  Breakdown by classification: Conformant · Above Max · Below Min
  Results without reference limit — treated as interpretive gap

  Page 3 · Critical Parameters
  ───────────────────────────────────────────────────────────────────
  Parameters ranked by non-conformance count and proportion
  Visual: ranking bar chart with absolute and relative values

  Page 4 · Temporal Evolution
  ───────────────────────────────────────────────────────────────────
  Conformance trend over time via DimData relationship
  Supports identification of deterioration or improvement patterns

  Page 5 · Analysis by Parameter
  ───────────────────────────────────────────────────────────────────
  Detailed breakdown per environmental parameter
  Cross-filter enabled for parameter-level drill-down

  Page 6 · Analysis by Collection Point
  ───────────────────────────────────────────────────────────────────
  Non-conformance incidence per monitoring location
  Highlights hotspots in the collection network

  Page 7 · Analysis by Analyst
  ───────────────────────────────────────────────────────────────────
  Operational traceability — results linked by responsible analyst
  Not a direct attribution of causality; operational record-keeping

  Page 8 · Technical Validation
  ───────────────────────────────────────────────────────────────────
  Row-level audit table: date · type · point · parameter · value
  Limit min/max · classification · conformance flags
  Answers: why was this result classified as conformant / non-conformant?
```

---

## ƒ DAX Measures

All measures are versioned in `powerbi/dax/medidas_base.dax`.

```DAX
Total Resultados =
COUNTROWS ( FatoResultadosConformidade )
```

```DAX
Resultados Com Limite =
CALCULATE (
    [Total Resultados],
    FatoResultadosConformidade[IndicadorComLimite] = 1
)
```

```DAX
Resultados Sem Limite =
CALCULATE (
    [Total Resultados],
    FatoResultadosConformidade[IndicadorComLimite] = 0
)
```

```DAX
Resultados Conformes =
CALCULATE (
    [Total Resultados],
    FatoResultadosConformidade[IndicadorNaoConforme] = 0,
    FatoResultadosConformidade[IndicadorComLimite] = 1
)
```

```DAX
Resultados Nao Conformes =
CALCULATE (
    [Total Resultados],
    FatoResultadosConformidade[IndicadorNaoConforme] = 1
)
```

```DAX
Taxa Conformidade =
DIVIDE ( [Resultados Conformes], [Resultados Com Limite] )
```

```DAX
Parametros Criticos =
CALCULATE (
    DISTINCTCOUNT ( FatoResultadosConformidade[NomeParametro] ),
    FatoResultadosConformidade[IndicadorNaoConforme] = 1
)
```

```DAX
Pontos Afetados =
CALCULATE (
    DISTINCTCOUNT ( FatoResultadosConformidade[NomePonto] ),
    FatoResultadosConformidade[IndicadorNaoConforme] = 1
)
```

---

## 📐 Indicator Governance

| Indicator | Definition |
|---|---|
| **Total Results** | All rows in `FatoResultadosConformidade` within the current filter context |
| **Results with Limit** | Results with an applicable minimum or maximum reference value |
| **Results without Limit** | Results with no registered reference limit — interpretive gap, not a data error |
| **Conformant Results** | Results with a limit where the value falls within the acceptable range |
| **Non-Conformant Results** | Results exceeding the maximum or falling below the minimum reference |
| **Conformance Rate** | `Conformant / Results with Limit` — excludes limit-less results from denominator |
| **Critical Parameters** | Parameters with at least one non-conformance in the current filter context |
| **Affected Points** | Collection points with at least one non-conformance in the current filter context |

> All indicators respect the active filter context. Values change dynamically with page-level slicers and cross-filters.

---

## ⚖ Technical Decisions

| Decision | Rationale |
|---|---|
| SQL Server as single source of conformance truth | The Power BI layer does not re-implement classification logic; it consumes pre-classified data from official views |
| `FatoResultadosConformidade` as the central fact table | Simplifies the semantic model; avoids redundant dimension tables for a didactic dataset |
| `DimData` as an explicit time dimension | Enables temporal analysis without relying on implicit date hierarchies |
| `IndicadorNaoConforme` as a numeric flag | Enables clean `CALCULATE` filter predicates without text-based conditions |
| `IndicadorComLimite` as a separate flag | Separates "limit-less results" from conformance computation; avoids denominator inflation |
| Page 8 (Technical Validation) as an audit surface | Provides full row-level traceability — critical for credibility in regulatory-adjacent contexts |
| CSV export via Python script | Decouples the BI layer from live SQL Server dependency; supports offline demonstration |

Full documentation: `docs/decisoes_tecnicas.md` · `docs/modelo_semantico.md` · `docs/blueprint_relatorio.md`

---

## ✔ Validation Indicators

Expected final state, consistent with `QualidadeAmbiental_SQLServer`:

| Indicator | Expected |
|---|---|
| Total analytical results | 72 |
| Results with reference limit | 57 |
| Results without reference limit | 15 |
| Conformant results (with limit) | 50 |
| Non-conformant results (with limit) | 7 |
| Conformance rate | 87.7% |

These numbers mirror the validated state of the SQL Server layer and serve as the acceptance criteria for any data refresh or model update.

---

## 📁 Repository Structure

```
QualidadeAmbiental_PowerBI/
│
├── assets/
│   └── screenshots/                       # Dashboard page screenshots
│
├── data/
│   └── exports/                           # CSV exports from SQL Server views
│       ├── .gitkeep
│       └── README.md                      # Export format documentation
│
├── docs/
│   ├── blueprint_relatorio.md             # Page-by-page report specification
│   ├── decisoes_tecnicas.md               # Technical design decisions log
│   ├── dicionario_bi.md                   # BI field-level dictionary
│   ├── escopo_analitico.md                # Analytical scope and boundaries
│   ├── medidas_dax.md                     # Full DAX measure reference
│   ├── modelo_semantico.md                # Semantic model documentation
│   ├── plano_paginas.md                   # Page planning and layout logic
│   └── storytelling.md                   # Narrative flow and audience design
│
├── powerbi/
│   ├── dax/
│   │   └── medidas_base.dax               # Versioned DAX measures
│   └── powerquery/
│       └── importacao_csv.md              # Power Query transformation steps
│
├── scripts/
│   └── exportar_views_powerbi.py          # Python export script (pyodbc)
│
├── .env.example                           # Environment variable template
├── .gitignore                             # Excludes CSV exports and .pbix binaries
├── CHANGELOG.md
├── QualidadeAmbiental_Dashboard.pbix      # Power BI Desktop report file
├── README.md
└── requirements.txt                       # Python dependencies (pyodbc, etc.)
```

> CSV export files are not tracked in the public repository. The `.pbix` binary is included for direct portfolio access.

---

## ▶ How to Open

**Direct access (no SQL Server required):**

```
1. Clone or download the repository
2. Open QualidadeAmbiental_Dashboard.pbix in Power BI Desktop
```

**With local data refresh:**

```powershell
# Configure environment variables
cp .env.example .env
# Edit .env with your SQL Server instance details

# Export views to CSV
python .\scripts\exportar_views_powerbi.py --auth windows

# Refresh data source in Power BI Desktop
# Data source path: data/exports/
```

> The export script connects via `pyodbc` using Windows Authentication. See `docs/decisoes_tecnicas.md` for connection configuration details.

---

## ⚠ Limitations

- All data and reference limits are **didactic** — not legal or regulatory thresholds.
- Results without a reference limit are treated as an interpretive gap, not a data quality error.
- Analyst-level analysis represents operational record traceability, not causal attribution.
- CSV export files are not version-controlled. The exported dataset reflects the SQL Server state at time of export.
- The `.pbix` file is a binary. Diff tracking of report changes is not available through standard Git tooling.

---

## 🛠 Technologies

[![Power BI](https://img.shields.io/badge/Power%20BI-F2C811?style=flat-square&logo=powerbi&logoColor=black)](https://powerbi.microsoft.com)
[![DAX](https://img.shields.io/badge/DAX-0078D4?style=flat-square&logo=microsoft&logoColor=white)](#)
[![Power Query](https://img.shields.io/badge/Power%20Query-217346?style=flat-square&logo=microsoft&logoColor=white)](#)
[![SQL Server](https://img.shields.io/badge/SQL%20Server-CC2927?style=flat-square&logo=microsoftsqlserver&logoColor=white)](#)
[![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)](#)
[![pyodbc](https://img.shields.io/badge/pyodbc-3776AB?style=flat-square&logo=python&logoColor=white)](#)
[![Git](https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white)](#)

---

<div align="center">

<br/>

```
QualidadeAmbiental_PowerBI · Analytics Layer · Portfolio Complete
```

*Part of the QualidadeAmbiental data ecosystem →*
[`QualidadeAmbiental_SQLServer`](https://github.com/your-user/QualidadeAmbiental_SQLServer)

</div>
